import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import deepseek_chat as m
class T(unittest.TestCase):
    def test_split(self):
        chat = m.DeepSeekChat(); chat.ask("Why")
        got = chat.receive({"content": "Because.", "reasoning_content": "Steps."})
        self.assertEqual(got["reasoning"], "Steps.")
        self.assertEqual(chat.messages[-1]["content"], "Because.")
    def test_trace_required(self):
        chat = m.DeepSeekChat(); chat.ask("Why")
        with self.assertRaises(ValueError):
            chat.receive({"content": "Because.", "reasoning_content": " "})
    def test_blank_prompt(self):
        with self.assertRaises(ValueError):
            m.DeepSeekChat().ask("  ")
