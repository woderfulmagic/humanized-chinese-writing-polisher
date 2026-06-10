#!/usr/bin/env python3
"""Clean SRT subtitle files into plain Chinese text.

Usage:
  python scripts/clean_srt.py style_samples --out cleaned_style_samples
  python scripts/clean_srt.py one_video.srt --out cleaned.txt

The script removes sequence numbers, timestamps, common tags, duplicate blank lines,
and keeps the spoken text for style analysis.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Iterable, List

TIMESTAMP_RE = re.compile(r"^\s*\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}\s*-->\s*\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}.*$")
SEQ_RE = re.compile(r"^\s*\d+\s*$")
TAG_RE = re.compile(r"<[^>]+>")
BRACKET_NOISE_RE = re.compile(r"[\[【（(](?:音乐|掌声|笑声|字幕|旁白|音效|music|applause|laughter)[\]】）)]", re.I)
SPACE_RE = re.compile(r"[ \t]+")


def read_text(path: Path) -> str:
    for encoding in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(encoding="utf-8", errors="replace")


def clean_srt_text(text: str) -> str:
    lines: List[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            lines.append("")
            continue
        if SEQ_RE.match(line):
            continue
        if TIMESTAMP_RE.match(line):
            continue
        line = TAG_RE.sub("", line)
        line = BRACKET_NOISE_RE.sub("", line)
        line = SPACE_RE.sub(" ", line).strip()
        if line:
            lines.append(line)

    # Merge subtitle fragments into readable paragraphs.
    paragraphs: List[str] = []
    buffer: List[str] = []
    terminal = set("。！？!?；;")

    def flush() -> None:
        nonlocal buffer
        if buffer:
            paragraph = "".join(buffer)
            paragraph = re.sub(r"\s+", " ", paragraph).strip()
            if paragraph:
                paragraphs.append(paragraph)
        buffer = []

    blank_count = 0
    for line in lines:
        if not line:
            blank_count += 1
            if blank_count >= 2:
                flush()
            continue
        blank_count = 0
        if buffer and not buffer[-1].endswith(tuple(terminal)):
            buffer.append(line)
        else:
            if buffer:
                flush()
            buffer.append(line)
        if line and line[-1] in terminal:
            flush()
    flush()

    return "\n\n".join(paragraphs).strip() + "\n"


def iter_input_files(path: Path) -> Iterable[Path]:
    if path.is_file():
        yield path
    else:
        for suffix in ("*.srt", "*.txt", "*.md"):
            yield from sorted(path.rglob(suffix))


def write_output(input_path: Path, output_root: Path, source_root: Path | None) -> Path:
    text = clean_srt_text(read_text(input_path))
    if source_root and source_root.is_dir():
        rel = input_path.relative_to(source_root)
        out_path = output_root / rel.with_suffix(".txt")
    else:
        if output_root.suffix:
            out_path = output_root
        else:
            out_path = output_root / input_path.with_suffix(".txt").name
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Clean SRT/TXT/MD style samples into plain text.")
    parser.add_argument("input", help="Input SRT file or directory containing SRT/TXT/MD files.")
    parser.add_argument("--out", required=True, help="Output file or directory.")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    output_path = Path(args.out).expanduser().resolve()
    if not input_path.exists():
        raise SystemExit(f"Input does not exist: {input_path}")

    source_root = input_path if input_path.is_dir() else None
    outputs = []
    for file_path in iter_input_files(input_path):
        outputs.append(write_output(file_path, output_path, source_root))

    if not outputs:
        raise SystemExit("No .srt, .txt, or .md files found.")

    print(f"Cleaned {len(outputs)} file(s):")
    for path in outputs:
        print(f"- {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
