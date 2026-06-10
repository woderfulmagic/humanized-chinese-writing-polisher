import collections
import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "corpus_stats.py"


def load_module():
    spec = importlib.util.spec_from_file_location("corpus_stats", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


corpus_stats = load_module()


class CorpusStatsTests(unittest.TestCase):
    def test_sentence_lengths_count_only_chinese_characters(self):
        text = "你会发现，AI 写稿最大的问题不是错。It is fine!\n说白了，它不知道你怎么说话。"

        result = corpus_stats.sentence_lengths(text)

        self.assertEqual([14, 12], result)

    def test_punctuation_and_phrase_counts(self):
        text = "你会发现，问题来了。说白了，先别急。"

        punct = corpus_stats.punctuation_counts(text)
        phrases = corpus_stats.phrase_counts(text)

        self.assertEqual(collections.Counter({"，": 2, "。": 2}), punct)
        self.assertEqual(1, phrases["你会发现"])
        self.assertEqual(1, phrases["问题来了"])
        self.assertEqual(1, phrases["说白了"])
        self.assertEqual(1, phrases["先别急"])

    def test_make_report_contains_core_sections_and_observations(self):
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "sample.txt"
            sample.write_text("你会发现，问题来了。\n说白了，先别急。", encoding="utf-8")

            report = corpus_stats.make_report(Path(tmp))

        self.assertIn("# 风格样本统计报告", report)
        self.assertIn("- 文件数：1", report)
        self.assertIn("## 标点习惯", report)
        self.assertIn("## 常见口语短语", report)
        self.assertIn("句子整体偏短", report)


if __name__ == "__main__":
    unittest.main()
