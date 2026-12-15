"""Kiểm chứng tự động yêu cầu phi chức năng NFR03 (xử lý lỗi) và NFR04 (bảo trì).

Chạy từ thư mục gốc: python -m unittest tests.test_nfr -v
NFR02 (người mới làm theo README) cần người thật nên không kiểm tự động: xem docs/KIEM_CHUNG_NFR.md.
"""
import ast
import copy
import json
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from src.data import MachineFileError, load_machine, machine_from_dict, machine_to_dict
from src.simulator import simulate
from src.validator import SUPPORTED_RULES, Validator

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
CORE_PACKAGES = ("data", "validator", "simulator")  # các module không được phụ thuộc giao diện
FORBIDDEN_IMPORTS = ("PySide6", "shiboken6", "src.gui")


def core_files():
    return sorted(p for pkg in CORE_PACKAGES for p in (ROOT / "src" / pkg).glob("*.py"))


class TestNFR04Maintainability(unittest.TestCase):
    def test_core_modules_do_not_import_gui(self):
        for path in core_files():
            tree = ast.parse(path.read_text(encoding="utf-8-sig"))
            for node in ast.walk(tree):
                names = []
                if isinstance(node, ast.Import):
                    names = [a.name for a in node.names]
                elif isinstance(node, ast.ImportFrom):
                    names = [node.module or ""]
                for name in names:
                    self.assertFalse(name.startswith(FORBIDDEN_IMPORTS), f"{path.name} import {name}")

    def test_core_runs_without_pyside6(self):
        """Chặn PySide6 rồi chạy đủ luồng nạp máy, kiểm tra, mô phỏng: chứng minh lõi tách khỏi giao diện."""
        code = (
            "import sys; sys.modules['PySide6'] = None\n"
            "from src.data import load_machine\n"
            "from src.validator import Validator\n"
            "from src.simulator import simulate\n"
            "m = load_machine('examples/mealy_sample.json')\n"
            "assert Validator.validate(m).is_valid\n"
            "assert simulate(m, '0110').success\n"
        )
        result = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_every_core_class_and_function_has_docstring(self):
        missing = []
        for path in core_files():
            if path.name == "__init__.py":
                continue
            tree = ast.parse(path.read_text(encoding="utf-8-sig"))
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and not ast.get_docstring(node):
                    missing.append(f"{path.name}:{node.name}")
        self.assertEqual(missing, [], "thiếu chú thích (docstring)")

    def test_expected_modules_exist(self):
        for rel in ("src/data/models.py", "src/data/machine_io.py", "src/validator/validator.py",
                    "src/simulator/engine.py", "src/gui/main_window.py"):
            self.assertTrue((ROOT / rel).is_file(), rel)


def mutate(rng, data):
    """Tạo một biến thể sai của dữ liệu máy: xóa trường, đổi kiểu, lồng sâu, thêm rác."""
    d = copy.deepcopy(data)
    junk = [None, 0, 1.5, True, [], {}, "", "x", [None], [[]], {"a": 1}, ["a", 1]]
    for _ in range(rng.randint(1, 3)):
        op = rng.choice(["delete", "retype", "retype_transition", "drop_transition_key", "duplicate"])
        if op == "delete" and d:
            d.pop(rng.choice(list(d)), None)
        elif op == "retype" and d:
            d[rng.choice(list(d))] = rng.choice(junk)
        elif op == "retype_transition" and isinstance(d.get("transitions"), list) and d["transitions"]:
            d["transitions"][rng.randrange(len(d["transitions"]))] = rng.choice(junk)
        elif op == "drop_transition_key" and isinstance(d.get("transitions"), list):
            ts = [t for t in d["transitions"] if isinstance(t, dict) and t]
            if ts:
                ts[rng.randrange(len(ts))].pop(rng.choice(["from", "input", "to", "output"]), None)
        elif op == "duplicate" and isinstance(d.get("transitions"), list) and d["transitions"]:
            d["transitions"].append(copy.deepcopy(d["transitions"][0]))
    return d


class TestNFR03ErrorHandling(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = {p: json.loads(p.read_text(encoding="utf-8-sig")) for p in sorted(EXAMPLES.glob("mealy_*.json"))}

    def test_malformed_dicts_only_raise_machine_file_error(self):
        """1500 biến thể sai: chỉ được trả về máy hoặc MachineFileError có thông báo; không ngoại lệ khác."""
        rng = random.Random(2026)
        rejected = accepted = 0
        for i in range(1500):
            data = mutate(rng, rng.choice(list(self.base.values())))
            try:
                machine = machine_from_dict(data)
            except MachineFileError as e:
                self.assertGreater(len(str(e)), 10, f"thông báo quá ngắn ở biến thể {i}")
                rejected += 1
                continue
            accepted += 1
            report = Validator.validate(machine)  # không được ném ngoại lệ
            for issue in (*report.errors, *report.warnings):
                self.assertIn(issue.code, SUPPORTED_RULES)
                self.assertTrue(issue.message.strip())
            simulate(machine, "01")  # không được ném ngoại lệ
        self.assertGreater(rejected, 100)
        self.assertGreater(accepted, 10)

    def test_broken_files_raise_machine_file_error(self):
        cases = {
            "rong": b"",
            "khong_phai_json": "không phải json".encode("utf-8"),
            "json_cut_ngang": b'{"states": ["q0"',
            "long_sau": b"[" * 100000,
            "nhi_phan": bytes(range(256)),
            "bom_sai": b"\xef\xbb\xbf{",
        }
        with tempfile.TemporaryDirectory() as tmp:
            for name, content in cases.items():
                path = Path(tmp) / f"{name}.json"
                path.write_bytes(content)
                with self.assertRaises(MachineFileError, msg=name) as ctx:
                    load_machine(path)
                self.assertTrue(str(ctx.exception).strip(), name)
            with self.assertRaises(MachineFileError):
                load_machine(Path(tmp) / "khong_ton_tai.json")
            with self.assertRaises(MachineFileError):
                load_machine(tmp)  # thư mục thay vì file

    def test_simulation_never_raises_on_random_input(self):
        rng = random.Random(7)
        for path, data in self.base.items():
            machine = machine_from_dict(data)
            alphabet = list(machine.input_alphabet) + ["#", "é", " ", "ab"]
            for _ in range(200):
                text = [rng.choice(alphabet) for _ in range(rng.randint(0, 30))]
                result = simulate(machine, text)
                if not result.success:
                    self.assertTrue(result.error.strip(), path.name)

    def test_invalid_input_message_names_symbol_and_position(self):
        machine = load_machine(EXAMPLES / "mealy_sample.json")
        result = simulate(machine, "01x1")
        self.assertFalse(result.success)
        self.assertIn("'x'", result.error)
        self.assertIn("3", result.error)  # vị trí 3 (đếm từ 1)

    def test_missing_transition_message_names_state_and_step(self):
        machine = load_machine(EXAMPLES / "mealy_thieu.json")
        result = simulate(machine, "11")
        self.assertFalse(result.success)
        self.assertIn("q0", result.error)
        self.assertIn("1", result.error)

    def test_validator_messages_name_the_offending_item(self):
        data = machine_to_dict(load_machine(EXAMPLES / "mealy_sample.json"))
        data["states"] = ["q0", "q1", "q0"]
        data["start_state"] = "qz"
        data["transitions"][0]["to"] = "qy"
        report = Validator.validate(machine_from_dict(data))
        text = " | ".join(i.message for i in report.errors)
        for needle in ("'q0'", "'qz'", "'qy'"):
            self.assertIn(needle, text)
        dup = machine_to_dict(load_machine(EXAMPLES / "mealy_sample.json"))
        dup["transitions"].append(dict(dup["transitions"][0]))
        dup_text = " | ".join(i.message for i in Validator.validate(machine_from_dict(dup)).errors)
        self.assertIn("V4", dup_text)
        self.assertIn(f"({dup['transitions'][0]['from']}, {dup['transitions'][0]['input']})", dup_text)


if __name__ == "__main__":
    unittest.main()
