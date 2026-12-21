import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "helpers" / "render.py"
SPEC = importlib.util.spec_from_file_location("video_use_render", MODULE_PATH)
assert SPEC and SPEC.loader
render = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(render)


def chars(text, start=0.0, step=0.25):
    return [
        {"type": "word", "text": ch, "start": start + i * step,
         "end": start + (i + 1) * step}
        for i, ch in enumerate(text)
    ]


class CjkChunkTests(unittest.TestCase):
    def test_phrase_per_cue_no_spaces(self):
        chunks = render.chunk_words(chars("开饭时间早上九点至下午五点"))
        texts = [render.join_caption_text(c) for c in chunks]
        # 13 chars: one phrase cue, no 1-char tail flashing on its own
        self.assertEqual(texts, ["开饭时间早上九点至下午五点"])

    def test_punctuation_breaks(self):
        chunks = render.chunk_words(chars("大叔，我是律师不是法师"))
        texts = [render.join_caption_text(c) for c in chunks]
        self.assertEqual(texts[0], "大叔，")

    def test_mixed_latin_keeps_spaces(self):
        words = chars("我用") + [
            {"type": "word", "text": "Muse", "start": 0.5, "end": 0.9}
        ] + chars("剪视频", start=0.9)
        self.assertEqual(
            render.join_caption_text(words), "我用 Muse 剪视频"
        )


if __name__ == "__main__":
    unittest.main()
