#!/usr/bin/env python3
"""Render a 9:16 preview with Whisper subtitles and FFmpeg.
Only use source footage that you own or have permission to use.
"""
import argparse
import shutil
import subprocess
from pathlib import Path

import whisper


def run(command):
    print("+", " ".join(map(str, command)), flush=True)
    subprocess.run(command, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input video path")
    parser.add_argument("--output", default="output/short.mp4")
    parser.add_argument("--language", choices=["hi", "en", "auto"], default="hi")
    args = parser.parse_args()

    source = Path(args.input)
    target = Path(args.output)
    if not source.is_file():
        raise SystemExit(f"Input video not found: {source}")
    if shutil.which("ffmpeg") is None:
        raise SystemExit("FFmpeg is not installed or not on PATH.")

    target.parent.mkdir(parents=True, exist_ok=True)
    subtitle = target.parent / "captions.srt"

    model = whisper.load_model("base")
    transcribe_options = {"verbose": False}
    if args.language != "auto":
        transcribe_options["language"] = args.language
    transcript = model.transcribe(str(source), **transcribe_options)

    def stamp(seconds):
        ms = max(0, int(round(seconds * 1000)))
        h, ms = divmod(ms, 3_600_000)
        m, ms = divmod(ms, 60_000)
        s, ms = divmod(ms, 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"

    with subtitle.open("w", encoding="utf-8") as f:
        for index, segment in enumerate(transcript.get("segments", []), 1):
            caption = " ".join(str(segment.get("text", "")).split()).replace("-->", "—>")
            if caption:
                f.write(
                    f"{index}\n{stamp(segment['start'])} --> {stamp(segment['end'])}\n"
                    f"{caption}\n\n"
                )

    # FFmpeg's subtitles filter burns the transcript into the video.
    subtitle_filter = (
        f"subtitles={subtitle.as_posix()}:"
        "force_style='FontName=Noto Sans Devanagari,FontSize=20,"
        "PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
        "BorderStyle=1,Outline=2,Shadow=1,Alignment=2,MarginV=60'"
    )
    video_filter = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920," + subtitle_filter
    )

    run([
        "ffmpeg", "-y", "-i", str(source),
        "-vf", video_filter,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
        "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart",
        str(target),
    ])
    print(f"Rendered: {target}")


if __name__ == "__main__":
    main()
