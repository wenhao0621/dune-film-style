"""校验单轨、无重叠剪辑计划，可选导出 Markdown 分镜单。Python 3.9+，仅用标准库。"""

import argparse
import csv
from fractions import Fraction
from pathlib import Path
import re
import string
import sys

FIELDS = ("shot,in_frame,out_frame,scale,frame_start,action,frame_end,"
          "camera,sound,asset,state_in,state_out,cut").split(",")


def check(path, target):
    rows, errors = [], []
    previous = None
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        if next(reader, None) != FIELDS:
            return [], ["表头须严格按以下顺序填写\n" + ",".join(FIELDS)]
        for index, values in enumerate(reader, 1):
            where = f"第 {index} 镜（CSV 第 {reader.line_num} 行）"
            if len(values) != len(FIELDS):
                errors.append(f"{where} 应有 {len(FIELDS)} 列，实际 {len(values)} 列")
                previous = None
                continue
            row = dict(zip(FIELDS, values))
            rows.append(row)
            empty = [key for key, value in row.items() if not value.strip()]
            if empty:
                errors.append(f"{where} 缺少 {', '.join(empty)}")
            for key in ("shot", "in_frame", "out_frame"):
                if not re.fullmatch(r"[0-9]+", row[key]):
                    errors.append(f"{where} {key} 必须是非负整数，实际 {row[key]!r}")
                    row[key] = None
                else:
                    row[key] = int(row[key])
            start, end = row["in_frame"], row["out_frame"]
            if row["shot"] is not None and row["shot"] != index:
                errors.append(f"{where} shot 应为 {index}，实际 {row['shot']}")
            if start is not None and end is not None and start >= end:
                errors.append(f"{where} 空区间或倒序 [{start}, {end})，出帧必须大于入帧")
            if index == 1 and start not in (None, 0):
                errors.append(f"{where} 必须从第 0 帧开始，实际 {start}")
            if row["asset"] != rows[0]["asset"]:
                errors.append(f"{where} asset 应为 {rows[0]['asset']!r}，实际 {row['asset']!r}")
            if previous:
                last = previous["out_frame"]
                if start is not None and last is not None and start != last:
                    kind = "缺口" if start > last else "重叠"
                    errors.append(f"{where} 与前镜有{kind}，入帧应为 {last}，实际 {start}")
                if previous["state_out"] != row["state_in"]:
                    errors.append(f"{where} 状态不连续，前镜 state_out 为 {previous['state_out']!r}，"
                                  f"本镜 state_in 为 {row['state_in']!r}")
            previous = row
    if not rows:
        errors.append("没有有效的镜头行")
    elif previous and previous["out_frame"] not in (None, target):
        errors.append(f"总帧数不符，末镜 out_frame 应为 {target}，实际 {previous['out_frame']}")
    return rows, errors


def cell(text):
    # 用实体保护管道符、反斜线、HTML 和 Markdown 控制符，保留单元格内换行。
    return "<br>".join("".join(f"&#{ord(c)};" if c in string.punctuation else c
                              for c in line) for line in text.splitlines())


def storyboard(rows, fps, seconds):
    lines = ["# 拍摄分镜单", "",
             f"{len(rows)} 镜 · {fps} fps · {seconds} 秒 · {rows[-1]['out_frame']} 帧",
             "", "帧号从 0 开始，含入帧，不含出帧。", "",
             "| 镜号 | 帧区间 | 帧数 | 景别 | 剪接 |", "|---:|---|---:|---|---|"]
    for row in rows:
        start, end = row["in_frame"], row["out_frame"]
        lines.append(f"| {row['shot']:02d} | [{start}, {end}) | {end-start} "
                     f"| {cell(row['scale'])} | {cell(row['cut'])} |")
    for row in rows:
        lines += ["", f"## 镜头 {row['shot']:02d} · {cell(row['scale'])}", "",
                  f"**道具** {cell(row['asset'])}　{cell(row['state_in'])} → {cell(row['state_out'])}",
                  "", "| 项目 | 拍摄要求 |", "|---|---|"]
        for label, key in (("首帧", "frame_start"), ("动作", "action"), ("尾帧", "frame_end"),
                           ("机位与运动", "camera"), ("声音", "sound"), ("剪接", "cut")):
            lines.append(f"| {label} | {cell(row[key])} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="UTF-8 分镜 CSV")
    parser.add_argument("--fps", required=True, type=int, help="正整数帧率")
    parser.add_argument("--seconds", required=True, help="计划总秒数，可含小数")
    parser.add_argument("--markdown", type=Path, help="新建 Markdown 分镜单，拒绝覆盖")
    args = parser.parse_args()
    if args.fps <= 0 or not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", args.seconds):
        parser.error("帧率须为正整数，秒数须为正数")
    target = args.fps * Fraction(args.seconds)
    if target <= 0 or target.denominator != 1:
        parser.error("帧率乘以秒数须为正整数帧")
    try:
        rows, errors = check(args.csv, int(target))
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        if args.markdown:
            content = storyboard(rows, args.fps, args.seconds)
            with args.markdown.open("x", encoding="utf-8", newline="\n") as output:
                output.write(content)
    except FileExistsError:
        print(f"文件已存在，拒绝覆盖 {args.markdown}", file=sys.stderr)
        return 1
    except (OSError, csv.Error, ValueError) as error:
        print(f"读写或解析失败 {error}", file=sys.stderr)
        return 1
    print(f"校验通过，{len(rows)} 镜，{target} 帧，{args.fps} fps，{args.seconds} 秒")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if not stream.isatty():
            stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
