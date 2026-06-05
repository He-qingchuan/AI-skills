#!/usr/bin/env python3
import argparse
import http.server
import json
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright


DEFAULT_HTML = "第1课时_伦理基础与历史案例_星空分段语音互动版.html"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def run(cmd, cwd=None):
    result = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if result.returncode != 0:
        raise RuntimeError(
            "Command failed:\n"
            + " ".join(str(part) for part in cmd)
            + "\nSTDOUT:\n"
            + result.stdout
            + "\nSTDERR:\n"
            + result.stderr
        )
    return result.stdout.strip()


def ensure_tools():
    missing = [tool for tool in ("ffmpeg", "ffprobe") if not shutil.which(tool)]
    if missing:
        raise RuntimeError("Missing required tool(s): " + ", ".join(missing))


def start_server(directory):
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(directory), **kwargs)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, f"http://127.0.0.1:{httpd.server_address[1]}"


def duration_seconds(path):
    return float(run([
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=nw=1:nk=1",
        str(path),
    ]))


def make_silence(output, duration):
    run([
        "ffmpeg",
        "-y",
        "-f",
        "lavfi",
        "-i",
        "anullsrc=r=32000:cl=mono",
        "-t",
        f"{duration:.3f}",
        "-c:a",
        "libmp3lame",
        "-b:a",
        "128k",
        str(output),
    ])


def normalize_segments(raw_segments):
    normalized = []
    for item in raw_segments:
        if isinstance(item, str):
            normalized.append({"audio": item, "duration": 0, "silent": False})
        elif isinstance(item, dict):
            audio = item.get("audio")
            duration = float(item.get("duration") or 0)
            normalized.append({"audio": audio, "duration": duration, "silent": not bool(audio)})
        else:
            raise RuntimeError(f"Unsupported segment descriptor: {item!r}")
    return normalized


def concat_audio(root, segments, output, tmp_dir):
    list_file = output.with_suffix(".concat.txt")
    lines = []
    for index, segment in enumerate(segments, 1):
        rel = segment.get("audio")
        if rel:
            path = (root / rel).resolve()
            if not path.exists():
                raise RuntimeError(f"Missing audio file: {path}")
        else:
            duration = max(0.05, float(segment.get("duration") or 0))
            path = tmp_dir / f"silent-{index:04d}-{duration:.3f}.mp3"
            make_silence(path, duration)
        escaped = str(path).replace("'", "'\\''")
        lines.append(f"file '{escaped}'")
    list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    run([
        "ffmpeg",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        str(list_file),
        "-c:a",
        "libmp3lame",
        "-b:a",
        "128k",
        str(output),
    ])


def resolve_background_music(root, args, html_config):
    if args.no_background_music:
        return None
    src = args.background_music or (html_config or {}).get("src") or ""
    if not src:
        return None
    path = Path(src)
    if not path.is_absolute():
        path = root / src
    if not path.exists():
        raise RuntimeError(f"Background music file not found: {path}")
    gain_db = args.background_gain_db
    if gain_db is None:
        gain_db = float((html_config or {}).get("gainDb") or -24)
    return {
        "path": path.resolve(),
        "gain_db": float(gain_db),
        "title": (html_config or {}).get("title") or path.stem,
    }


def mix_background_music(voice_audio, music_info, output):
    if not music_info:
        shutil.copy2(voice_audio, output)
        return
    run([
        "ffmpeg",
        "-y",
        "-i",
        str(voice_audio),
        "-stream_loop",
        "-1",
        "-i",
        str(music_info["path"]),
        "-filter_complex",
        f"[1:a]volume={music_info['gain_db']}dB[bg];[0:a][bg]amix=inputs=2:duration=first:dropout_transition=0[a]",
        "-map",
        "[a]",
        "-c:a",
        "libmp3lame",
        "-b:a",
        "128k",
        str(output),
    ])


def start_ffmpeg(output, audio, width, height, fps, crf):
    return subprocess.Popen(
        [
            "ffmpeg",
            "-y",
            "-f",
            "image2pipe",
            "-vcodec",
            "mjpeg",
            "-framerate",
            str(fps),
            "-i",
            "pipe:0",
            "-i",
            str(audio),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            str(crf),
            "-pix_fmt",
            "yuv420p",
            "-r",
            str(fps),
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-shortest",
            "-movflags",
            "+faststart",
            str(output),
        ],
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main():
    parser = argparse.ArgumentParser(description="Render the lesson HTML through its export timeline.")
    parser.add_argument("--html", default=DEFAULT_HTML)
    parser.add_argument("--output", default="第1课时_伦理基础与历史案例_星空分段语音互动版_时间轴导出版.mp4")
    parser.add_argument("--width", type=int, default=1600)
    parser.add_argument("--height", type=int, default=900)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--crf", type=int, default=18)
    parser.add_argument("--jpeg-quality", type=int, default=92)
    parser.add_argument("--limit-seconds", type=float, default=0, help="Debug: render only the first N seconds.")
    parser.add_argument("--background-music", default="", help="Optional background music file. Overrides HTML config.")
    parser.add_argument("--background-gain-db", type=float, default=None, help="Background music gain in dB, e.g. -24.")
    parser.add_argument("--no-background-music", action="store_true", help="Disable background music mixing.")
    args = parser.parse_args()

    ensure_tools()
    root = Path(__file__).resolve().parent
    html_path = root / args.html
    if not html_path.exists():
        raise RuntimeError(f"HTML file not found: {html_path}")
    output = (root / args.output).resolve()

    with tempfile.TemporaryDirectory(prefix="lesson-timeline-render-") as tmp:
        tmp_dir = Path(tmp)
        audio_out = tmp_dir / "timeline_audio.mp3"
        mixed_audio_out = tmp_dir / "timeline_audio_mixed.mp3"
        server, base_url = start_server(root)
        try:
            url = f"{base_url}/{args.html}?export=1"
            chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
            with sync_playwright() as p:
                browser = p.chromium.launch(
                    headless=True,
                    executable_path=chrome,
                    args=[
                        "--disable-background-timer-throttling",
                        "--disable-renderer-backgrounding",
                        "--disable-backgrounding-occluded-windows",
                        "--no-sandbox",
                    ],
                )
                page = browser.new_page(viewport={"width": args.width, "height": args.height}, device_scale_factor=1)
                page.goto(url, wait_until="networkidle")
                page.wait_for_function("window.__deckExport && window.__deckExport.mode === true")
                page.wait_for_function(
                    """() => {
                        const frame = document.querySelector('.background-frame');
                        return Boolean(frame?.contentWindow?.__backgroundExport?.seek);
                    }"""
                )
                page.wait_for_function("document.readyState === 'complete'")
                page.wait_for_timeout(800)

                raw_segments = page.evaluate("window.__deckExport.segments()")
                segments = normalize_segments(raw_segments)
                durations = {
                    segment["audio"]: duration_seconds(root / segment["audio"])
                    for segment in segments
                    if segment.get("audio")
                }
                timeline_info = page.evaluate("(durations) => window.__deckExport.loadTimeline(durations)", durations)
                background_music_config = page.evaluate("() => window.__deckExport.backgroundMusic ? window.__deckExport.backgroundMusic() : null")

                concat_audio(root, segments, audio_out, tmp_dir)
                music_info = resolve_background_music(root, args, background_music_config)
                mix_background_music(audio_out, music_info, mixed_audio_out)
                total_duration = duration_seconds(mixed_audio_out)
                if args.limit_seconds > 0:
                    total_duration = min(total_duration, args.limit_seconds)

                frame_count = int(total_duration * args.fps + 0.999)
                print(f"URL: {url}")
                print(f"Output: {output}")
                print(f"Segments: {len(segments)}")
                print(f"Timeline: {json.dumps(timeline_info, ensure_ascii=False)}")
                print(f"Background music: {json.dumps(music_info, ensure_ascii=False, default=str)}")
                print(f"Duration: {total_duration:.3f}s")
                print(f"Frames: {frame_count} @ {args.fps}fps")

                ffmpeg = start_ffmpeg(output, mixed_audio_out, args.width, args.height, args.fps, args.crf)
                started = time.time()
                try:
                    for frame in range(frame_count):
                        t = frame / args.fps
                        page.evaluate("(time) => window.__deckExport.seek(time)", t)
                        jpg = page.screenshot(type="jpeg", quality=args.jpeg_quality)
                        ffmpeg.stdin.write(jpg)
                        if frame and frame % max(args.fps * 10, 1) == 0:
                            elapsed = time.time() - started
                            done = frame / frame_count
                            eta = elapsed / max(done, 0.001) - elapsed
                            print(f"frame {frame}/{frame_count}  {done * 100:.1f}%  eta {eta:.0f}s", flush=True)
                    ffmpeg.stdin.close()
                    ffmpeg.wait(timeout=180)
                finally:
                    if ffmpeg.poll() is None:
                        ffmpeg.kill()
                    browser.close()
                if ffmpeg.returncode != 0:
                    raise RuntimeError(f"FFmpeg failed with return code {ffmpeg.returncode}")
        finally:
            server.shutdown()
            server.server_close()

    print(f"Done: {output}")
    print(f"Output duration: {duration_seconds(output):.3f}s")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
