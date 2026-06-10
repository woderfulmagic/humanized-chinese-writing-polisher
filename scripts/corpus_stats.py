#!/usr/bin/env python3
"""Generate lightweight style statistics for Chinese writing samples.

Usage:
  python scripts/corpus_stats.py cleaned_style_samples --out style_report.md

This script does not require external packages. It is intentionally simple: the goal is
not perfect NLP, but a quick report that helps a human/assistant notice rhythm,
punctuation habits, and recurring oral phrases.
"""
from __future__ import annotations

import argparse
import collections
import re
from pathlib import Path
from typing import Iterable, List

SENTENCE_SPLIT_RE = re.compile(r"[。！？!?；;\n]+")
CHINESE_CHAR_RE = re.compile(r"[\u4e00-\u9fff]")
PHRASE_CANDIDATES = [
    "说白了", "其实", "你会发现", "问题是", "问题来了", "很简单", "你看", "然后", "因为",
    "说实话", "换句话说", "本质上", "真正", "核心", "明白我的意思吗", "有一说一",
    "但问题是", "所以说", "说到底", "先别急", "举个例子", "比如说",
]


def read_text(path: Path) -> str:
    for encoding in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(encoding="utf-8", errors="replace")


def iter_files(path: Path) -> Iterable[Path]:
    if path.is_file():
        yield path
    else:
        for suffix in ("*.txt", "*.md", "*.srt"):
            yield from sorted(path.rglob(suffix))


def sentence_lengths(text: str) -> List[int]:
    sentences = [s.strip() for s in SENTENCE_SPLIT_RE.split(text) if s.strip()]
    return [len(CHINESE_CHAR_RE.findall(s)) for s in sentences if CHINESE_CHAR_RE.search(s)]


def punctuation_counts(text: str) -> collections.Counter[str]:
    chars = "，。！？；：、,.!?;:"
    return collections.Counter(ch for ch in text if ch in chars)


def phrase_counts(text: str) -> collections.Counter[str]:
    return collections.Counter({p: text.count(p) for p in PHRASE_CANDIDATES if text.count(p) > 0})


def make_report(input_path: Path) -> str:
    paths = list(iter_files(input_path))
    texts = [(p, read_text(p)) for p in paths]
    full_text = "\n".join(t for _, t in texts)
    char_count = len(CHINESE_CHAR_RE.findall(full_text))
    lengths = sentence_lengths(full_text)
    punct = punctuation_counts(full_text)
    phrases = phrase_counts(full_text)

    avg_len = sum(lengths) / len(lengths) if lengths else 0
    max_len = max(lengths) if lengths else 0
    short_ratio = sum(1 for x in lengths if x <= 15) / len(lengths) if lengths else 0
    long_ratio = sum(1 for x in lengths if x >= 40) / len(lengths) if lengths else 0

    lines = []
    lines.append("# 风格样本统计报告")
    lines.append("")
    lines.append(f"- 文件数：{len(paths)}")
    lines.append(f"- 中文字符数：{char_count}")
    lines.append(f"- 句子数：{len(lengths)}")
    lines.append(f"- 平均句长：{avg_len:.1f} 个中文字符")
    lines.append(f"- 最长句：{max_len} 个中文字符")
    lines.append(f"- 短句比例（<=15 字）：{short_ratio:.1%}")
    lines.append(f"- 长句比例（>=40 字）：{long_ratio:.1%}")
    lines.append("")
    lines.append("## 标点习惯")
    lines.append("")
    if punct:
        for ch, count in punct.most_common():
            lines.append(f"- `{ch}`：{count}")
    else:
        lines.append("- 未检测到明显标点。")
    lines.append("")
    lines.append("## 常见口语短语")
    lines.append("")
    if phrases:
        for phrase, count in phrases.most_common():
            lines.append(f"- {phrase}：{count}")
    else:
        lines.append("- 未命中内置候选口语短语。")
    lines.append("")
    lines.append("## 可用于风格画像的观察")
    lines.append("")
    if avg_len <= 20:
        lines.append("- 句子整体偏短，适合口播和短视频节奏。")
    elif avg_len >= 35:
        lines.append("- 句子整体偏长，润色口播稿时建议主动拆句。")
    else:
        lines.append("- 句子长度中等，可根据用途调整为更口语或更文章化。")
    if long_ratio > 0.2:
        lines.append("- 长句比例偏高，可能需要检查是否有书面腔或信息过密。")
    if phrases:
        top_phrase = phrases.most_common(1)[0][0]
        lines.append(f"- 高频口语短语包括“{top_phrase}”，可少量保留作为个人风格。")
    lines.append("")
    lines.append("## 文件列表")
    lines.append("")
    for p in paths:
        lines.append(f"- {p}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate lightweight stats for Chinese style samples.")
    parser.add_argument("input", help="Input text file or directory.")
    parser.add_argument("--out", help="Output Markdown report. If omitted, print to stdout.")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        raise SystemExit(f"Input does not exist: {input_path}")

    report = make_report(input_path)
    if args.out:
        out_path = Path(args.out).expanduser().resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report, encoding="utf-8")
        print(f"Wrote report: {out_path}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
