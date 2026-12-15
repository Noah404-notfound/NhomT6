"""Chạy từng ca trong tests/test_cases.json như một test của unittest.

Chạy từ thư mục gốc: python -m unittest discover -s tests -v
Logic so sánh dùng chung với run_tests.py (hàm run_case).
"""
import json
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS_DIR))

from run_tests import run_case

CASES = json.loads((TESTS_DIR / "test_cases.json").read_text(encoding="utf-8-sig"))["cases"]


class TestCases(unittest.TestCase):
    """Mỗi ca JSON được gắn thành một hàm test_<mã> ở bên dưới."""


def _make_test(case):
    def test(self):
        ok, actual = run_case(case)
        self.assertTrue(ok, f"{case['id']}: mong đợi {case['expected']}, thực tế {actual}")

    test.__doc__ = f"{case['id']}: {case['desc']}"
    return test


for _case in CASES:
    _name = "test_" + _case["id"].replace("-", "_")
    if hasattr(TestCases, _name):
        raise ValueError(f"Trùng mã test: {_case['id']}")
    setattr(TestCases, _name, _make_test(_case))


if __name__ == "__main__":
    unittest.main()
