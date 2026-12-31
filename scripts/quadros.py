#!/usr/bin/env python3
"""Folhas de contato com tempo e deteccao de cortes para decupar lutas.

  python3 quadros.py VIDEO --start 14 --end 24 --fps 8 --out PASTA
  python3 quadros.py VIDEO --start 14 --end 60 --cuts
Precisa de ffmpeg, ffprobe e Pillow. Roda tudo no computador.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path


def seconds(value):
    total = 0.0
    for part in str(value).split(":"):
        total = total * 60 + float(part)
    return total


def probe(video):
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height,r_frame_rate:format=duration", "-of", "json", video])
    data = json.loads(raw)
    s = data["streams"][0]
    a, b = s["r_frame_rate"].split("/")
    return s["width"], s["height"], int(a) / int(b), float(data["format"]["duration"])


def find_cuts(video, start, end, threshold):
    run = subprocess.run(
        ["ffmpeg", "-hide_banner", "-ss", str(start), "-t", str(end - start), "-i", video,
         "-vf", f"scale=320:-2,select='gt(scene,{threshold})',showinfo", "-an", "-f", "null", "-"],
        stderr=subprocess.PIPE, text=True)
    if run.returncode:
        sys.exit(run.stderr[-800:])
    cuts = []
    for t in re.findall(r"pts_time:([0-9.]+)", run.stderr):
        t = round(start + float(t), 3)
        if not cuts or t - cuts[-1] > 0.13:  # quadros vizinhos sao o mesmo corte
            cuts.append(t)
    return cuts


def sheets(video, start, end, fps, cols, rows, width, out):
    from PIL import Image, ImageDraw, ImageFont
    w, h, _, _ = probe(video)
    height = round(width * h / w / 2) * 2
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(end - start), "-i", video,
         "-vf", f"fps={fps}:round=near:start_time=0,scale={width}:{height}",
         "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    size = width * height * 3
    count = len(raw) // size
    try:
        font = ImageFont.load_default(size=20)
    except TypeError:
        font = ImageFont.load_default()
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for first in range(0, count, cols * rows):
        n = min(cols * rows, count - first)
        page = Image.new("RGB", (cols * width, -(-n // cols) * height))
        draw = ImageDraw.Draw(page)
        for i in range(n):
            k = first + i
            tile = Image.frombytes("RGB", (width, height), raw[k * size:(k + 1) * size])
            x, y = i % cols * width, i // cols * height
            page.paste(tile, (x, y))
            draw.rectangle((x, y, x + 78, y + 24), fill="black")
            draw.text((x + 4, y + 1), f"{start + k / fps:.2f}", fill="yellow", font=font)
        path = out / f"folha_{start + first / fps:07.2f}.jpg"
        page.save(path, quality=88)
        made.append(str(path))
    return made


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("video")
    p.add_argument("--start", default="0")
    p.add_argument("--end")
    p.add_argument("--fps", type=float, default=8)
    p.add_argument("--cols", type=int, default=4)
    p.add_argument("--rows", type=int, default=6)
    p.add_argument("--width", type=int, default=480)
    p.add_argument("--out", type=Path, default=Path("folhas"))
    p.add_argument("--cuts", action="store_true", help="so lista os candidatos a corte")
    p.add_argument("--threshold", type=float, default=0.10)
    a = p.parse_args()
    _, _, rate, duration = probe(a.video)
    start = seconds(a.start)
    end = min(seconds(a.end) if a.end else duration, duration)
    if not 0 <= start < end:
        p.error("trecho invalido")
    if not 0 < a.fps <= rate:
        p.error(f"--fps deve ficar entre 0 e {rate:g}")
    if a.cuts:
        print(json.dumps({"fps": rate, "cuts": find_cuts(a.video, start, end, a.threshold)}))
    else:
        print("\n".join(sheets(a.video, start, end, a.fps, a.cols, a.rows, a.width, a.out)))


if __name__ == "__main__":
    main()
