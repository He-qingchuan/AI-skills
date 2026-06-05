#!/usr/bin/env python3
"""Extract a .docx file into Markdown plus media assets.

This intentionally uses only the Python standard library so the skill can work
in minimal environments. It is a semantic starting point for course design, not
a pixel-perfect Word renderer.
"""

import argparse
import re
import shutil
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def qname(prefix, tag):
    return f"{{{NS[prefix]}}}{tag}"


def read_xml(zf, name):
    try:
        return ET.fromstring(zf.read(name))
    except KeyError:
        return None


def load_relationships(zf):
    rels = {}
    root = read_xml(zf, "word/_rels/document.xml.rels")
    if root is None:
        return rels
    for rel in root.findall("rel:Relationship", NS):
        rels[rel.attrib.get("Id")] = {
            "type": rel.attrib.get("Type", ""),
            "target": rel.attrib.get("Target", ""),
            "mode": rel.attrib.get("TargetMode", ""),
        }
    return rels


def safe_name(name, fallback):
    cleaned = re.sub(r"[^A-Za-z0-9._\-\u4e00-\u9fff]+", "_", Path(name).name)
    return cleaned or fallback


def copy_media(zf, rels, output_dir):
    media_dir = output_dir / "media"
    media_dir.mkdir(parents=True, exist_ok=True)
    media_by_rel = {}
    used = set()
    for rel_id, rel in rels.items():
        target = rel["target"]
        if not target.startswith("media/"):
            continue
        source = "word/" + target
        fallback = f"{rel_id}{Path(target).suffix or '.bin'}"
        name = safe_name(target, fallback)
        if name in used:
            stem, suffix = Path(name).stem, Path(name).suffix
            i = 2
            while f"{stem}_{i}{suffix}" in used:
                i += 1
            name = f"{stem}_{i}{suffix}"
        used.add(name)
        dest = media_dir / name
        with zf.open(source) as src, dest.open("wb") as out:
            shutil.copyfileobj(src, out)
        media_by_rel[rel_id] = f"media/{name}"
    return media_by_rel


def paragraph_style(paragraph):
    style = paragraph.find("w:pPr/w:pStyle", NS)
    return style.attrib.get(qname("w", "val"), "") if style is not None else ""


def iter_text_and_images(node, rels, media_by_rel):
    parts = []
    for child in node.iter():
        if child.tag == qname("w", "t"):
            parts.append(child.text or "")
        elif child.tag == qname("w", "tab"):
            parts.append("\t")
        elif child.tag == qname("w", "br"):
            parts.append("\n")
        elif child.tag == qname("a", "blip"):
            rid = child.attrib.get(qname("r", "embed")) or child.attrib.get(qname("r", "link"))
            if rid and rid in media_by_rel:
                parts.append(f"\n\n![图片]({media_by_rel[rid]})\n\n")
    return "".join(parts)


def paragraph_to_markdown(paragraph, rels, media_by_rel):
    chunks = []
    for child in paragraph:
        if child.tag == qname("w", "hyperlink"):
            rid = child.attrib.get(qname("r", "id"))
            text = iter_text_and_images(child, rels, media_by_rel).strip()
            url = rels.get(rid, {}).get("target")
            if text and url:
                chunks.append(f"[{text}]({url})")
            else:
                chunks.append(text)
        else:
            chunks.append(iter_text_and_images(child, rels, media_by_rel))

    text = "".join(chunks).strip()
    if not text:
        return ""

    style = paragraph_style(paragraph).lower()
    if "heading1" in style or style in {"1", "title"}:
        return f"# {text}"
    if "heading2" in style or style == "2":
        return f"## {text}"
    if "heading3" in style or style == "3":
        return f"### {text}"

    num_pr = paragraph.find("w:pPr/w:numPr", NS)
    if num_pr is not None:
        return f"- {text}"

    return text


def table_to_markdown(table, rels, media_by_rel):
    rows = []
    for tr in table.findall("w:tr", NS):
        cells = []
        for tc in tr.findall("w:tc", NS):
            cell_parts = []
            for paragraph in tc.findall("w:p", NS):
                part = paragraph_to_markdown(paragraph, rels, media_by_rel)
                if part:
                    cell_parts.append(part.replace("\n", "<br>"))
            cells.append(" ".join(cell_parts).strip())
        if cells:
            rows.append(cells)
    if not rows:
        return ""
    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]
    lines = [
        "| " + " | ".join(rows[0]) + " |",
        "| " + " | ".join(["---"] * width) + " |",
    ]
    for row in rows[1:]:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def convert_docx(docx_path, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(docx_path) as zf:
        document = read_xml(zf, "word/document.xml")
        if document is None:
            raise RuntimeError("word/document.xml not found; this does not look like a valid .docx")
        rels = load_relationships(zf)
        media_by_rel = copy_media(zf, rels, output_dir)
        body = document.find("w:body", NS)
        blocks = []
        for child in body:
            if child.tag == qname("w", "p"):
                md = paragraph_to_markdown(child, rels, media_by_rel)
            elif child.tag == qname("w", "tbl"):
                md = table_to_markdown(child, rels, media_by_rel)
            else:
                md = ""
            if md:
                blocks.append(md)

    markdown = "\n\n".join(blocks).strip() + "\n"
    out = output_dir / "source.md"
    out.write_text(markdown, encoding="utf-8")
    return out


def main():
    parser = argparse.ArgumentParser(description="Convert .docx to source.md and extracted media.")
    parser.add_argument("docx", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    if not args.docx.exists():
        raise SystemExit(f"Input not found: {args.docx}")
    out = convert_docx(args.docx, args.output_dir)
    print(out)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
