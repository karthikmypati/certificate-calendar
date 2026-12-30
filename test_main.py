import json
import unittest
from pathlib import Path

from main import analyze


class AnalysisTest(unittest.TestCase):
    def check_result(self, data, expected):
        result = json.loads(json.dumps(analyze(data), allow_nan=False))
        self.assertEqual(result, expected)

    def test_documented_example(self):
        example = Path(__file__).with_name("example.json").read_text(encoding="utf-8")
        self.check_result(json.loads(example), [{'service': 'docs', 'days': -1, 'state': 'expired'}, {'service': 'portal', 'days': 10, 'state': 'due'}])

    def test_second_case(self):
        self.check_result({'today': '2024-02-28', 'horizon': 1, 'expires': {'leap': '2024-03-01'}}, [])


if __name__ == "__main__":
    unittest.main()
