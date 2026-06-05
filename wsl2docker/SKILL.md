---
name: wsl2docker
description: >
  将 WSL2 Ubuntu 系统完整导出为 Docker 镜像。当用户想把 WSL 中的 Linux 环境（含所有已安装软件、
  配置、用户数据）打包成 Docker 镜像以便移植、分发或在 Docker 中运行时使用此技能。
  触发条件：用户提到"WSL 转 Docker"、"导出 WSL 为镜像"、"WSL 打包成容器"、
  "把 Ubuntu 系统做成 Docker 镜像"、或将 WSL 环境容器化等需求。
---

# WSL2Docker

将 WSL2 中的 Ubuntu 系统完整导出为 Docker 镜像。

## 前置条件

- Windows 10/11 + WSL2
- WSL 发行版为 Ubuntu（其他发行版同理，包管理器不同）
- 目标机器有足够磁盘空间（导出 tar 约等于 WSL 已用空间，Docker 镜像另需约 1.5x 空间）

## 完整流程

### 第一步：导出 WSL 为 tar（在 Windows 上操作）

在 **Windows PowerShell**（管理员）中执行：

```powershell
# 查看 WSL 发行版名字
wsl --list --verbose

# 停掉 WSL，确保文件系统不在写入
wsl --shutdown

# 导出
wsl --export Ubuntu-24.04 E:\path\to\ubuntu_backup.tar
```

**输出**：一个完整的 rootfs tar 文件，包含所有 `apt install` 的软件、pip/conda 环境、手动编译的程序、配置文件、用户数据（/home 下）。

**不会被包含的**：
- WSL 挂载的 Windows 驱动器（如 `/mnt/c`、`/mnt/d`）——tar 里只有空目录，不影响使用
- WSL 内核模块、systemd 服务运行状态——Docker 内会重建

> 导出前如果想减小体积，可在 WSL 内先清理：`sudo apt clean && sudo apt autoremove --purge && rm -rf /tmp/* /var/tmp/* ~/.cache`

### 第二步：安装 Docker（在 WSL Linux 端操作）

**先检查 Docker 是否已安装**：

```bash
docker --version 2>/dev/null && echo "Docker 已安装" || echo "需要安装"
```

**如未安装，则安装**：

```bash
sudo apt update
sudo apt install -y docker.io
sudo service docker start

# 可选：免 sudo 使用 docker
sudo usermod -aG docker $USER
newgrp docker
```

### 第三步：导入 tar 为 Docker 镜像

**关键原则：不要在 Windows 挂载的路径上直接操作 docker import，必须先拷贝到 Linux 本地 ext4 文件系统**。

WSL 跨文件系统 I/O（Windows NTFS 通过 9p 协议 → WSL）在导入大文件时会导致数据写入不完整，镜像变成一个无法运行的空壳。

```bash
# 1. 拷贝 tar 到本地 ext4（例如 /tmp）
cp /path/to/ubuntu_backup.tar /tmp/ubuntu.tar

# 2. 导入为 Docker 镜像
docker import /tmp/ubuntu.tar wsl-ubuntu:latest

# 3. 导入完成后删除临时 tar 释放空间
rm /tmp/ubuntu.tar
```

导入 20GB 左右的 tar 预计需要 15-25 分钟，期间 `docker import` 不输出进度，完成后打印 sha256 哈希。

### 第四步：验证镜像可用

```bash
# 查看镜像
docker images

# 测试基本功能
docker run --rm wsl-ubuntu:latest cat /etc/os-release

# 检查已安装软件包数量
docker run --rm wsl-ubuntu:latest dpkg -l | grep '^ii' | wc -l

# 进入交互式 shell
docker run -it wsl-ubuntu:latest /bin/bash
```

## 常见问题

### `docker run` 卡住无响应

**根因**：Docker 29.x 使用 containerd 的 overlayfs snapshotter，而不是传统的 `/var/lib/docker/overlay2`。导入过程中 containerd 内存引用与磁盘数据不一致导致容器无法启动。

**解决——完全重置 Docker 状态后重新导入**：

```bash
sudo service docker stop
sudo service containerd stop
sudo rm -rf /var/lib/docker /var/lib/containerd
sudo service containerd start
sudo service docker start
# 然后从第三步重新导入
```

### `docker import` 很久且镜像列表为空

正常——`docker import` 在完全结束前不会在 `docker images` 中显示。观察磁盘使用变化判断是否在写入：

```bash
watch -n 5 'df -h / | grep -v tmpfs'
```

如果 / 分区已用空间持续增长，说明数据在正常写入，等待完成即可。

### 导入后 `docker images` 显示镜像但容器无法启动

检查 `/var/lib/docker/overlay2/` 是否存在且有内容。如果 overlay2 目录为空或不存在但镜像列表显示有数据，说明数据写入了 `/var/lib/containerd/` 但未正确提交。按上述"完全重置"步骤处理。

### 导入时进程卡住（`read_bytes: 0`）

检查 `/proc/<pid>/io` 文件：

```bash
ps aux | grep 'docker import' | grep -v grep
sudo cat /proc/<PID>/io | grep read_bytes
```

如果 `rchar` 持续增长但 `read_bytes` 始终为 0，说明数据被页面缓存拦截但未实际落盘。杀掉进程，确认 tar 在本地 ext4 上，重新导入。

## 镜像特点

- 与原始 WSL 环境的文件系统完全一致
- 默认无 CMD/ENTRYPOINT，需显式指定运行命令
- Approx 体积：21GB 原始 tar → 9.8GB Docker content size（约压缩至 50%）
- `/mnt/*`、`/opencode_*` 等挂载点保留为空目录

## 使用示例

```bash
# 运行原始 WSL 中的软件
docker run --rm wsl-ubuntu:latest python3 script.py

# 作为开发环境
docker run -it -v $(pwd):/workspace wsl-ubuntu:latest /bin/bash

# 导出为新的 tar（分发用）
docker save wsl-ubuntu:latest -o wsl-ubuntu-image.tar
```
