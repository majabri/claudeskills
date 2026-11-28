#!/usr/bin/env python3
"""Weekly full-length compilation for YouTube: one regular (non-Short) video per week.

Long-form watch time is what counts toward YouTube's 4,000 watch hours, Shorts don't.
This stitches the week's Kings episodes (Instagram reels with the required hashtag) into
one 16:9 video with chapters and uploads it as a normal video.

  python3 scripts/compile.py [--days 7] [--until YYYY-MM-DD] [--min-episodes 5] [--publish]

Without --publish it only builds the file and prints the plan. Each week is uploaded
once (remembered in state.json under "compilations").
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import common
import instagram
from common import env, load_state, log, save_state

TAG_RE = re.compile(r"(?<!\w)#\w+")


def _story(caption: str) -> str:
    for line in (caption or "").splitlines():
        text = TAG_RE.sub("", line).strip(" \t-|·")
        if re.search(r"[A-Za-z؀-ۿ]{2,}", text) and not re.match(r"(?i)^follow\b", text):
            return text
    return ""


def _scene(caption: str, required: str) -> str:
    """'#AfternoonGrind' -> 'Afternoon Grind' (first hashtag that isn't the series tag or generic)."""
    skip = {required.lower(), "#familycomedy", "#nocap", "#familycrew", "#dadlife", "#littlekings"}
    for t in TAG_RE.findall(caption or ""):
        if t.lower() not in skip:
            return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", t[1:])
    return ""


def _ts(seconds: float) -> str:
    s = int(seconds)
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"


def _normalize(src: Path, dst: Path) -> float:
    """1920x1080, 30fps, stereo AAC; vertical clips sit on a blurred copy of themselves."""
    vf = ("[0:v]split=2[bg][fg];"
          "[bg]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=24:2,eq=brightness=-0.08[b];"
          "[fg]scale=1920:1080:force_original_aspect_ratio=decrease[f];"
          "[b][f]overlay=(W-w)/2:(H-h)/2,fps=30,format=yuv420p[v]")
    has_audio = bool(subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(src)],
        capture_output=True, text=True).stdout.strip())
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(src)]
    if not has_audio:
        cmd += ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"]
    cmd += ["-filter_complex", vf, "-map", "[v]", "-map", "0:a:0" if has_audio else "1:a:0",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
            "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", "-shortest", str(dst)]
    subprocess.run(cmd, check=True)
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", str(dst)], capture_output=True, text=True).stdout.strip())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--until", help="end date (exclusive), YYYY-MM-DD; default: the most recent Sunday "
                    "(so each run in a week targets the same Sunday-to-Saturday week)")
    ap.add_argument("--min-episodes", type=int, default=5)
    ap.add_argument("--publish", action="store_true")
    args = ap.parse_args()

    required = env("CROSSPOST_REQUIRE_TAG", "#DadAndHisLittleKings")
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    until = (datetime.strptime(args.until, "%Y-%m-%d").replace(tzinfo=timezone.utc) if args.until
             else today - timedelta(days=(today.weekday() + 1) % 7))
    since = until - timedelta(days=args.days)
    week_key = f"{since:%Y-%m-%d}..{until:%Y-%m-%d}"

    state = load_state()
    if week_key in state.get("compilations", {}):
        print(json.dumps({"skipped": "already uploaded", "week": week_key, **state["compilations"][week_key]}))
        return 0

    rest = state.get("cooldown", {}).get("youtube")
    if args.publish and rest and (datetime.now(timezone.utc) - datetime.fromisoformat(rest["at"])).total_seconds() < 12 * 3600:
        print(json.dumps({"skipped": "YouTube is resting at its daily upload limit", "week": week_key}))
        return 0

    eps = []
    for v in instagram.list_videos(all_pages=True):
        ts = datetime.strptime(v["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        if since <= ts < until and required.lower() in (v.get("caption") or "").lower() and v.get("media_url"):
            eps.append((ts, v))
    eps.sort(key=lambda x: x[0])
    if len(eps) < args.min_episodes:
        print(json.dumps({"skipped": f"only {len(eps)} episodes", "week": week_key}))
        return 0

    work = Path(tempfile.mkdtemp(prefix="kings-week-"))
    parts, chapters, t = [], [], 0.0
    for i, (ts, v) in enumerate(eps, 1):
        raw = instagram.download(v, work / "raw")
        norm = work / f"part{i:03d}.mp4"
        dur = _normalize(raw, norm)
        name = _story(v.get("caption")) or _scene(v.get("caption"), required) or "Episode"
        chapters.append(f"{_ts(t)} {name[:90]}")
        parts.append(norm)
        t += dur
        log(f"  part {i}/{len(eps)}: {dur:.0f}s")
    listing = work / "list.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in parts))
    out = work / f"kings-week-{since:%Y%m%d}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-c", "copy", "-movflags", "+faststart", str(out)], check=True)

    last = until - timedelta(days=1)
    span = f"{since:%b %-d}–{last:%-d}" if since.month == last.month else f"{since:%b %-d}–{last:%b %-d}"
    title = f"Dad & His Little Kings 👑 Full Week {span} ({len(eps)} Episodes)"
    description = (
        "DAD & HIS LITTLE KINGS 👑 A whole week of family comedy in one video.\n"
        "Dad vs the clock. Kings vs the plan 😂\n\n"
        "Episodes:\n" + "\n".join(chapters) +
        "\n\nNew episodes every day. Follow the kings on Instagram: @abookrsh3kings\n\n"
        "#DadAndHisLittleKings #FamilyComedy #Cartoon #FamilyFun")
    plan = {"week": week_key, "episodes": len(eps), "minutes": round(t / 60, 1), "title": title,
            "file": str(out)}
    if not args.publish:
        print(json.dumps({**plan, "chapters": chapters}, ensure_ascii=False, indent=1))
        return 0

    import youtube
    res = youtube.upload(out, description, {"title": title, "description": description})
    with common.state_lock():
        st = load_state()
        st.setdefault("compilations", {})[week_key] = {**res, "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                                       "episodes": len(eps), "minutes": plan["minutes"]}
        save_state(st)
    print(json.dumps({**plan, **res}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
