"""Test mục 5.2. Chạy từ thư mục gốc: python -m unittest tests.test_data -v"""
import json
import tempfile
import unittest
from pathlib import Path

from src.data import MachineFileError, Transition, load_machine, machine_to_dict, save_machine

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"
MACHINE_FILES = sorted(EXAMPLES.glob("mealy_*.json"))


class TestLoad(unittest.TestCase):
    def test_load_sample(self):
        m = load_machine(EXAMPLES / "mealy_sample.json")
        self.assertEqual(m.states, ["q0", "q1"])
        self.assertEqual(m.start_state, "q0")
        self.assertEqual(len(m.transitions), 4)
        self.assertEqual(m.find("q0", "1"), Transition("q0", "1", "q1", "1"))
        self.assertIsNone(m.find("q9", "1"))

    def test_missing_transition_machine_loads(self):
        m = load_machine(EXAMPLES / "mealy_thieu.json")
        self.assertEqual(len(m.transitions), 2)
        self.assertIsNone(m.find("q0", "1"))

    def test_all_examples_round_trip(self):
        self.assertGreaterEqual(len(MACHINE_FILES), 5)
        for f in MACHINE_FILES:
            with self.subTest(file=f.name), tempfile.TemporaryDirectory() as d:
                m = load_machine(f)
                out = Path(d) / "out.json"
                save_machine(m, out)
                self.assertEqual(machine_to_dict(load_machine(out)), machine_to_dict(m))

    def test_utf8_bom_file_loads(self):
        raw = (EXAMPLES / "mealy_sample.json").read_bytes()
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bom.json"
            p.write_bytes(b"\xef\xbb\xbf" + raw)
            m = load_machine(p)
        self.assertEqual(machine_to_dict(m), machine_to_dict(load_machine(EXAMPLES / "mealy_sample.json")))

    def test_extra_field_is_ignored(self):
        data = json.loads((EXAMPLES / "mealy_sample.json").read_text(encoding="utf-8"))
        data["input_string"] = "0101"  # trường thừa, ví dụ do giao diện lưu kèm
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "extra.json"
            p.write_text(json.dumps(data), encoding="utf-8")
            m = load_machine(p)
        self.assertEqual(machine_to_dict(m), machine_to_dict(load_machine(EXAMPLES / "mealy_sample.json")))

    def test_duplicate_transition_is_kept_not_overwritten(self):
        data = json.loads((EXAMPLES / "mealy_sample.json").read_text(encoding="utf-8"))
        data["transitions"].append({"from": "q0", "input": "0", "to": "q1", "output": "1"})
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "dup.json"
            p.write_text(json.dumps(data), encoding="utf-8")
            m = load_machine(p)
        self.assertEqual(len(m.transitions), 4)
        self.assertEqual(m.find("q0", "0").to_state, "q0")
        self.assertEqual(m.duplicates, [Transition("q0", "0", "q1", "1")])


class TestBadFiles(unittest.TestCase):
    def check(self, content, expected_text, raw=False):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.json"
            p.write_text(content if raw else json.dumps(content), encoding="utf-8")
            with self.assertRaises(MachineFileError) as ctx:
                load_machine(p)
        self.assertIn(expected_text, str(ctx.exception))

    def good(self):
        return json.loads((EXAMPLES / "mealy_sample.json").read_text(encoding="utf-8"))

    def test_file_not_found(self):
        with self.assertRaises(MachineFileError) as ctx:
            load_machine(EXAMPLES / "khong_ton_tai.json")
        self.assertIn("Không tìm thấy file", str(ctx.exception))

    def test_not_json(self):
        self.check('{"states": [', "không phải JSON hợp lệ", raw=True)

    def test_too_deeply_nested_json(self):
        self.check("[" * 100000, "lồng quá sâu", raw=True)

    def test_top_level_not_object(self):
        self.check([1, 2], "đối tượng JSON")

    def test_missing_field(self):
        d = self.good()
        del d["start_state"]
        self.check(d, "Thiếu trường bắt buộc 'start_state'")

    def test_wrong_type_list(self):
        d = self.good()
        d["states"] = "q0"
        self.check(d, "'states' phải là danh sách chuỗi")

    def test_wrong_type_in_list(self):
        d = self.good()
        d["input_alphabet"] = ["0", 1]
        self.check(d, "'input_alphabet' phần tử thứ 2")

    def test_transition_missing_key(self):
        d = self.good()
        del d["transitions"][2]["to"]
        self.check(d, "cung thứ 3: thiếu trường 'to'")

    def test_transition_wrong_type(self):
        d = self.good()
        d["transitions"][0]["output"] = 0
        self.check(d, "cung thứ 1: trường 'output' phải là chuỗi")

    def test_transitions_not_list(self):
        d = self.good()
        d["transitions"] = {}
        self.check(d, "'transitions' phải là danh sách")


if __name__ == "__main__":
    unittest.main()
