"""Measure a rendered video and tile review sheets from it, so a reviewer who cannot watch video can still judge it.

    uv run --with numpy --with pillow python review.py <video.mp4> <out_dir> [expected_seconds]

Prints one line per finding. FAIL lines are technical faults and set exit code 1. LOOK lines are facts that need eyes:
a hold may be intended, a one-frame flash almost never is. Writes into <out_dir>:
  overview.png   24 frames across the whole video at phone width (360 px): is the text still readable in a feed?
  hook.png       the first 3 seconds: frame 0 is the thumbnail, and the feed autoplays muted
  motion-N.png   12 consecutive frames from each of the four busiest moments: evenly spaced stills hide a broken move
"""
import io
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

SW, SH = 96, 54   # analysis size: small enough to hold every frame, large enough to see a card appear


def run(args):
    return subprocess.run(args, check=True, capture_output=True)


def runs(mask, fps, min_s):
    """[start_s, end_s] of each stretch of True at least min_s long."""
    out, start = [], None
    for i, m in enumerate(list(mask) + [False]):
        if m and start is None:
            start = i
        elif not m and start is not None:
            if (i - start) / fps >= min_s:
                out.append((start / fps, i / fps))
            start = None
    return out


def sheet(video, frames, fps, width, cols, path):
    sel = "+".join(f"eq(n\\,{f})" for f in frames)
    raw = run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"select='{sel}',scale={width}:-2", "-vsync", "0", "-f", "image2pipe", "-c:v", "png", "-"]).stdout
    sig = b"\x89PNG\r\n\x1a\n"
    tiles = [Image.open(io.BytesIO(sig + p)).convert("RGB") for p in raw.split(sig)[1:]]
    w, h = tiles[0].size
    out = Image.new("RGB", (w * cols, h * -(-len(tiles) // cols)), "black")
    for i, (im, f) in enumerate(zip(tiles, frames)):
        ImageDraw.Draw(im).text((6, 6), f"{f / fps:.2f}s", fill="red")
        out.paste(im, ((i % cols) * w, (i // cols) * h))
    out.save(path)
    print(path)


def main(video, out_dir, expected=None):
    os.makedirs(out_dir, exist_ok=True)
    info = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", video]).stdout)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    num, den = map(int, v["r_frame_rate"].split("/"))
    fps, dur = num / den, float(v["duration"])
    g = np.frombuffer(run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={SW}:{SH}", "-pix_fmt", "gray", "-f", "rawvideo", "-"]).stdout, np.uint8)
    g = g.reshape(-1, SH, SW).astype(np.float32)
    n, bad = len(g), False
    print(f"{v['width']}x{v['height']} {fps:g} fps, {n} frames, {dur:.2f}s, audio: {'%.2fs' % float(a['duration']) if a else 'none'}")

    if expected and abs(dur - expected) > 1 / fps:
        print(f"FAIL length is {dur:.2f}s, expected {expected:g}s"); bad = True
    if a and abs(float(a["duration"]) - dur) > .1:
        print(f"FAIL audio is {float(a['duration']):.2f}s against {dur:.2f}s of video"); bad = True

    d = np.abs(np.diff(g, axis=0)).mean((1, 2))          # change from each frame to the next, 0..255
    for s, e in runs(d < .12, fps, 1.0):
        print(f"LOOK nothing moves {s:.1f}-{e:.1f}s ({e - s:.1f}s)")
    still = sum(e - s for s, e in runs(d < .12, fps, 1.0)) / dur
    if still > .4:
        print(f"FAIL {still:.0%} of the video is frozen"); bad = True
    for s, e in runs(g.std((1, 2)) < 2, fps, .5):
        print(f"LOOK blank frame {s:.1f}-{e:.1f}s" + (" (frame 0 is the thumbnail)" if s == 0 else ""))
    # a frame unlike both neighbours while the neighbours match each other: a render glitch, not a cut
    skip = np.abs(g[2:] - g[:-2]).mean((1, 2))
    for i in np.where((d[:-1] > 12) & (d[1:] > 12) & (skip < 3))[0]:
        print(f"FAIL one-frame flash at {(i + 1) / fps:.2f}s (frame {i + 1})"); bad = True

    if a:
        log = subprocess.run(["ffmpeg", "-nostats", "-i", video, "-af", "ebur128,silencedetect=n=-50dB:d=1.5", "-f", "null", "-"], capture_output=True, text=True).stderr
        lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", log)
        if lufs:
            print(f"loudness {lufs[-1]} LUFS" + ("" if -17 <= float(lufs[-1]) <= -12 else "  LOOK outside -17..-12"))
        for s, e in re.findall(r"silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+)", log):
            print(f"LOOK silence {float(s):.1f}-{float(e):.1f}s")

    sheet(video, [round(i * (n - 1) / 23) for i in range(24)], fps, 360, 6, os.path.join(out_dir, "overview.png"))
    sheet(video, [min(n - 1, round(i * fps / 2)) for i in range(7)], fps, 640, 4, os.path.join(out_dir, "hook.png"))
    # 12-frame windows with the most sustained motion; clipping each step keeps a hard cut from outranking a move
    busy, starts = np.convolve(np.minimum(d, 8), np.ones(12), "valid"), []
    for i in np.argsort(busy)[::-1]:
        if all(abs(i - p) > 2 * fps for p in starts):
            starts.append(int(i))
        if len(starts) == 4:
            break
    for k, first in enumerate(sorted(starts)):
        sheet(video, list(range(first, first + 12)), fps, 480, 6, os.path.join(out_dir, f"motion-{k}.png"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) == 4 else None)
