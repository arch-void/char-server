import unittest

import pytest

from apps.conversations.prompts.inference import filter_jsons


class TestInference(unittest.TestCase):
    def setUp(self):
        self.high_confidence = {
            "char": "meiko",
            "confidence": 100,
            "commentary": "User directly addresses 'commander', which refers to Meiko's position",
        }
        self.low_confidence = {
            "char": "meiko",
            "confidence": 0,
            "commentary": "User directly addresses 'commander', which refers to Meiko's position",
        }

    def tearDown(self):
        # Optional: Clean up any resources if needed
        pass

    def test_filter(self):
        assert filter_jsons([self.high_confidence]) == [self.high_confidence]
        assert filter_jsons([self.low_confidence]) == []
