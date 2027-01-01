"""只读复核本地视频。需要 Python 3.9+ 和带 ebur128 真峰值支持的 FFmpeg。"""
import argparse
from collections import Counter
import os
from pathlib import Path
import re
import subprocess
import sys


def review(video, ffmpeg):
    if str(video).startswith(("//", "\\\\")) or not video.is_file():
        raise ValueError("请指定本地普通视频文件。")
    # 排除网络协议、播放列表和拼接脚本。只解码首条非封面视频及首条音轨。
    cmd = [
        ffmpeg, "-hide_banner", "-nostdin", "-nostats", "-xerror",
        "-protocol_whitelist", "file", "-format_whitelist",
        "mov,mp4,m4a,3gp,3g2,mj2,avi,matroska,webm,flv,mpeg,mpegts,asf,mxf,ogg,dv,h264,hevc",
        "-i", str(video.resolve()), "-map", "0:V:0", "-map", "0:a:0?",
        "-vf", "blackdetect=d=0.25:pic_th=0.98:pix_th=0.08,fps=2,"
               "showinfo=checksum=0,cropdetect=limit=0.10:round=2:reset=1:skip=0",
        "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-",
    ]
    env = os.environ.copy()
    env.pop("FFREPORT", None)
    env["AV_LOG_FORCE_NOCOLOR"] = "1"
    result = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                            encoding="utf-8", errors="replace", env=env)
    log = result.stderr
    if result.returncode:
        raise ValueError("FFmpeg 无法完成分析。请检查文件及滤镜支持。\n" + log[-600:])

    borders = Counter()
    size = None
    for line in log.splitlines():
        if "Parsed_showinfo" in line and (m := re.search(r"\bs:(\d+)x(\d+)", line)):
            size = tuple(map(int, m.groups()))
        if size and "Parsed_cropdetect" in line:
            m = re.search(r"crop=(\d+):(\d+):(\d+):(\d+)", line)
            if m:
                w, h, x, y = map(int, m.groups())
                if w and h and x + w <= size[0] and y + h <= size[1]:
                    borders[x, size[0] - x - w, y, size[1] - y - h] += 1

    print("仅供人工复核。暗景、淡出、宽银幕留边和静音可能是有意设计。")
    count = sum(borders.values())
    if count < 4:
        print("边框判断所需的有效画面不足 4 个样本。")
    else:
        edges, hits = borders.most_common(1)[0]
        if hits / count >= 0.8 and max(edges) >= 4:
            print(f"疑似持续暗边，左、右、上、下各 {edges} 像素（{hits}/{count} 个有效样本）。")
        else:
            print(f"未发现稳定暗边（每秒 2 帧，共 {count} 个有效样本）。")
    black = re.findall(r"black_start:(\S+)\s+black_end:(\S+)", log)
    print("疑似黑场（至少 0.25 秒）", "、".join(f"{a}–{b} 秒" for a, b in black) or "未检出")

    loudness = re.search(r"^\s*I:\s+([-\d.inf]+) LUFS", log, re.M)
    peak = re.search(r"^\s*Peak:\s+([-\d.inf]+) dB", log, re.M)
    if "Audio:" not in log:
        print("无音轨，跳过响度测量。")
    elif loudness and peak:
        value = loudness[1] + " LUFS" if float(loudness[1]) > -70 else "低于测量门限或片段过短"
        print(f"首条音轨综合响度 {value}，真峰值 {peak[1]} dBTP。")
    else:
        print("未能读取完整的音频测量结果，请人工复核。")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if not stream.isatty():
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path, help="本地视频路径")
    parser.add_argument("--ffmpeg", default="ffmpeg", help="本机 FFmpeg 可执行文件路径")
    args = parser.parse_args()
    try:
        review(args.video, args.ffmpeg)
    except (OSError, ValueError) as exc:
        sys.exit(f"分析未完成。{exc}")
