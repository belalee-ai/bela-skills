#!/usr/bin/env python3
"""
Extract millisecond-accurate word-level and segment-level timestamps from spoken video/audio
using faster-whisper, plus pause (> threshold) detection for rough-cut and keyword-onset sync.

Usage:
  bela-word-timeline <media_path> [--model large-v3-turbo|medium|small] [--lang zh] [--speed 1.0] [--pause-ms 600] [--out timeline.json] [--md timeline.md]
"""
import argparse
import json
import os
import sys
from pathlib import Path


def fmt_sec(sec: float) -> str:
    return f"{sec:.3f}s"


def main() -> int:
    parser = argparse.ArgumentParser(description="Millisecond word-level timeline extractor (faster-whisper)")
    parser.add_argument("media", help="Path to input video or audio file")
    parser.add_argument("--model", default=os.environ.get("BELA_WHISPER_MODEL", "small"),
                        help="Whisper model size or path (default: small; use large-v3-turbo for highest accuracy)")
    parser.add_argument("--lang", default="zh", help="Language code (default: zh; use auto for auto-detect)")
    parser.add_argument("--speed", type=float, default=1.0,
                        help="Playback speed divisor for output timeline (e.g. 1.1 maps raw timestamps to 1.1x timeline)")
    parser.add_argument("--pause-ms", type=int, default=600,
                        help="Gap threshold in ms (on effective timeline) to flag pauses for rough-cut (default: 600)")
    parser.add_argument("--prompt", default="以下是普通话口播，包含 AI、Agent、Skill、MCP、Gemini、Claude、DeepSeek、GitHub 等中英混排术语。",
                        help="Initial prompt to stabilize terminology and punctuation")
    parser.add_argument("--out", default="", help="Optional output JSON path")
    parser.add_argument("--md", default="", help="Optional output Markdown summary path")
    args = parser.parse_args()

    media_path = Path(args.media).expanduser().resolve()
    if not media_path.exists():
        print(f"Error: media file not found: {media_path}", file=sys.stderr)
        return 1

    if args.speed <= 0:
        print("Error: --speed must be > 0", file=sys.stderr)
        return 1

    from faster_whisper import WhisperModel

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    lang = None if args.lang == "auto" else args.lang
    segments_gen, info = model.transcribe(
        str(media_path),
        language=lang,
        initial_prompt=args.prompt,
        word_timestamps=True,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 250},
    )

    segments_out = []
    words_flat = []
    for idx, seg in enumerate(segments_gen):
        s_start = round(seg.start / args.speed, 3)
        s_end = round(seg.end / args.speed, 3)
        seg_words = []
        for w in (seg.words or []):
            w_text = w.word.strip()
            if not w_text:
                continue
            w_item = {
                "word": w_text,
                "start": round(w.start / args.speed, 3),
                "end": round(w.end / args.speed, 3),
                "raw_start": round(w.start, 3),
                "raw_end": round(w.end, 3),
                "prob": round(float(w.probability), 3),
            }
            seg_words.append(w_item)
            words_flat.append(w_item)
        segments_out.append({
            "index": idx,
            "start": s_start,
            "end": s_end,
            "raw_start": round(seg.start, 3),
            "raw_end": round(seg.end, 3),
            "text": seg.text.strip(),
            "words": seg_words,
        })

    pauses = []
    threshold_sec = args.pause_ms / 1000.0
    for i in range(1, len(words_flat)):
        prev_w = words_flat[i - 1]
        curr_w = words_flat[i]
        gap = round(curr_w["start"] - prev_w["end"], 3)
        if gap >= threshold_sec:
            pauses.append({
                "after_word": prev_w["word"],
                "before_word": curr_w["word"],
                "start": prev_w["end"],
                "end": curr_w["start"],
                "duration_ms": int(round(gap * 1000)),
            })

    result = {
        "media": str(media_path),
        "language": info.language,
        "raw_duration": round(info.duration, 3),
        "effective_speed": args.speed,
        "effective_duration": round(info.duration / args.speed, 3),
        "note": "Card/motion/SFX triggers MUST bind to keyword `start` (word onset), NEVER sentence start.",
        "segment_count": len(segments_out),
        "word_count": len(words_flat),
        "pauses_over_threshold": pauses,
        "segments": segments_out,
    }

    json_text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out:
        out_p = Path(args.out).expanduser().resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json_text, encoding="utf-8")

    if args.md:
        md_lines = [
            f"# 逐字毫秒时间轴：{media_path.name}",
            "",
            f"- 原始时长：`{result['raw_duration']}s` ｜ 有效倍速：`{args.speed}x` ｜ 折算时长：`{result['effective_duration']}s`",
            "- **卡点铁律**：所有切镜、花字、贴纸、重音音效必须卡在**关键词 `start`（出口瞬间）**，严禁卡句首。",
            "",
            "## 1. 分句与词级触发点",
            "",
            "| # | 区间 (s) | 台词 | 词级时间点 (word@start) |",
            "|---|---|---|---|",
        ]
        for s in segments_out:
            w_str = " ".join(f"`{w['word']}@{w['start']:.2f}`" for w in s["words"])
            md_lines.append(f"| {s['index']} | {s['start']:.2f}–{s['end']:.2f} | {s['text']} | {w_str} |")
        if pauses:
            md_lines.extend([
                "",
                f"## 2. 超过 {args.pause_ms}ms 的停顿气口（粗剪参考）",
                "",
                "| 起点 (s) | 终点 (s) | 时长 (ms) | 前后词 |",
                "|---|---|---|---|",
            ])
            for p in pauses:
                md_lines.append(f"| {p['start']:.3f} | {p['end']:.3f} | {p['duration_ms']} | `{p['after_word']}` → `{p['before_word']}` |")
        md_p = Path(args.md).expanduser().resolve()
        md_p.parent.mkdir(parents=True, exist_ok=True)
        md_p.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    if not args.out:
        print(json_text)
    else:
        print(f"Saved JSON timeline ({len(segments_out)} segments, {len(words_flat)} words, {len(pauses)} pauses) -> {args.out}")
        if args.md:
            print(f"Saved Markdown timeline -> {args.md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
