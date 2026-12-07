#!/usr/bin/env python3
"""
Waveform-first gentle silence trimmer with audio micro-crossfade for talking-head videos.
Preserves natural breathing pauses while cutting long awkward dead air cleanly.
"""

import argparse
import json
import os
import re
import subprocess
from pathlib import Path


def run_cmd(cmd: list[str], capture: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
    )


def get_duration(input_path: str) -> float:
    res = run_cmd(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            input_path,
        ],
        capture=True,
    )
    return float(res.stdout.strip())


def detect_silences(input_path: str, noise_db: float, min_silence_sec: float) -> list[tuple[float, float]]:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-i",
            input_path,
            "-af",
            f"silencedetect=noise={noise_db}dB:d={min_silence_sec}",
            "-f",
            "null",
            "-",
        ],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    starts = [float(m) for m in re.findall(r"silence_start:\s*([0-9.]+)", proc.stderr)]
    ends = [float(m) for m in re.findall(r"silence_end:\s*([0-9.]+)", proc.stderr)]
    silences = []
    for idx, start in enumerate(starts):
        end = ends[idx] if idx < len(ends) else get_duration(input_path)
        silences.append((start, end))
    return silences


def build_keep_segments(
    duration: float,
    silences: list[tuple[float, float]],
    pad_sec: float,
) -> list[tuple[float, float]]:
    if not silences:
        return [(0.0, duration)]
    keeps = []
    cursor = 0.0
    for s_start, s_end in silences:
        seg_end = min(duration, s_start + pad_sec)
        if seg_end > cursor + 0.05:
            keeps.append((cursor, seg_end))
        cursor = max(cursor, s_end - pad_sec)
    if duration > cursor + 0.05:
        keeps.append((cursor, duration))
    return keeps


def render_clean_video(
    input_path: str,
    segments: list[tuple[float, float]],
    output_video: str,
    crossfade_sec: float,
) -> None:
    if len(segments) == 1:
        s, e = segments[0]
        run_cmd(["ffmpeg", "-y", "-i", input_path, "-ss", f"{s:.3f}", "-to", f"{e:.3f}", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k", output_video])
        return

    filter_parts = []
    v_labels = []
    a_labels = []
    for i, (s, e) in enumerate(segments):
        filter_parts.append(f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS[v{i}]")
        filter_parts.append(f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS[a{i}]")
        v_labels.append(f"[v{i}]")
        a_labels.append(f"[a{i}]")

    # Concatenate video hard cuts cleanly
    v_concat = "".join(v_labels) + f"concat=n={len(segments)}:v=1:a=0[vout]"
    filter_parts.append(v_concat)

    # Chain micro-crossfade across audio cuts to eliminate pops and clicks
    prev_a = a_labels[0]
    for i in range(1, len(segments)):
        out_a = "[aout]" if i == len(segments) - 1 else f"[amix{i}]"
        filter_parts.append(
            f"{prev_a}{a_labels[i]}acrossfade=d={crossfade_sec:.3f}:c1=tri:c2=tri{out_a}"
        )
        prev_a = out_a

    filter_complex = ";".join(filter_parts)
    run_cmd(
        [
            "ffmpeg",
            "-y",
            "-i",
            input_path,
            "-filter_complex",
            filter_complex,
            "-map",
            "[vout]",
            "-map",
            "[aout]",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            output_video,
        ]
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Gentle waveform silence trimmer with audio micro-crossfade.")
    parser.add_argument("input", help="Path to raw talking-head video")
    parser.add_argument("--output-dir", default="./work", help="Working output directory")
    parser.add_argument("--noise-db", type=float, default=-32.0, help="Silence threshold in dB")
    parser.add_argument("--min-silence-ms", type=int, default=650, help="Minimum silence duration to trim in ms")
    parser.add_argument("--pad-ms", type=int, default=120, help="Natural breath padding kept around speech in ms")
    parser.add_argument("--crossfade-ms", type=int, default=25, help="Audio micro-crossfade duration in ms")
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    duration = get_duration(args.input)
    silences = detect_silences(args.input, args.noise_db, args.min_silence_ms / 1000.0)
    segments = build_keep_segments(duration, silences, args.pad_ms / 1000.0)

    clean_video = str(out_dir / "clean_video.mp4")
    clean_wav = str(out_dir / "clean_audio.wav")
    cut_map = str(out_dir / "cut_map.json")

    render_clean_video(args.input, segments, clean_video, args.crossfade_ms / 1000.0)
    run_cmd(["ffmpeg", "-y", "-i", clean_video, "-vn", "-ac", "1", "-ar", "16000", clean_wav])

    with open(cut_map, "w", encoding="utf-8") as f:
        json.dump(
            {
                "source": os.path.abspath(args.input),
                "original_duration_sec": round(duration, 3),
                "kept_segments": [{"start": round(s, 3), "end": round(e, 3)} for s, e in segments],
                "clean_video": os.path.abspath(clean_video),
                "clean_audio_wav": os.path.abspath(clean_wav),
            },
            f,
            ensure_ascii=False,
            indent=2,
        )
    print(f"Done. Kept {len(segments)} segments. Outputs written to {out_dir}")


if __name__ == "__main__":
    main()
