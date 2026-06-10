import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "clean_srt.py"


def load_module():
    spec = importlib.util.spec_from_file_location("clean_srt", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


clean_srt = load_module()


class CleanSrtTests(unittest.TestCase):
    def test_clean_srt_text_removes_srt_markup_and_noise(self):
        source = """1
00:00:00,000 --> 00:00:02,000
<i>你会发现，AI 写稿最大的问题不是错。</i>

2
00:00:02,100 --> 00:00:04,000
【音乐】它甚至太对了。
"""

        result = clean_srt.clean_srt_text(source)

        self.assertNotIn("00:00:00", result)
        self.assertNotIn("<i>", result)
        self.assertNotIn("【音乐】", result)
        self.assertIn("你会发现，AI 写稿最大的问题不是错。", result)
        self.assertIn("它甚至太对了。", result)

    def test_clean_srt_text_merges_fragments_until_sentence_end(self):
        source = """1
00:00:00,000 --> 00:00:01,000
你会发现

2
00:00:01,000 --> 00:00:02,000
AI 稿子最大的问题不是错。
"""

        result = clean_srt.clean_srt_text(source)

        self.assertEqual("你会发现AI 稿子最大的问题不是错。\n", result)

    def test_read_text_falls_back_to_gb18030(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.srt"
            path.write_bytes("说白了，先把话讲清楚。".encode("gb18030"))

            result = clean_srt.read_text(path)

        self.assertEqual("说白了，先把话讲清楚。", result)


if __name__ == "__main__":
    unittest.main()
