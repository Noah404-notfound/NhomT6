"""Unit tests for formal Mealy machine validation (V1-V6, QU01)."""
import unittest
from pathlib import Path

from src.data import Machine, Transition, load_machine, machine_from_dict
from src.validator import Validator

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"


class TestValidator(unittest.TestCase):
    def _base_data(self) -> dict:
        return {
            "states": ["q0", "q1"],
            "input_alphabet": ["0", "1"],
            "output_alphabet": ["A", "B"],
            "start_state": "q0",
            "transitions": [
                {"from": "q0", "input": "0", "to": "q1", "output": "A"},
                {"from": "q0", "input": "1", "to": "q0", "output": "B"},
                {"from": "q1", "input": "0", "to": "q0", "output": "B"},
                {"from": "q1", "input": "1", "to": "q1", "output": "A"},
            ],
        }

    def test_complete_sample_machines_and_mealy_test_pass(self):
        complete_files = [
            ROOT / "mealy_test.json",
            EXAMPLES / "mealy_sample.json",
            EXAMPLES / "mealy_adder.json",
            EXAMPLES / "mealy_parity.json",
            EXAMPLES / "mealy_seq101.json",
            EXAMPLES / "mealy_ung_dung.json",
        ]
        for path in complete_files:
            with self.subTest(file=path.name):
                report = Validator.validate(load_machine(path))
                self.assertTrue(report.is_valid)
                self.assertEqual(report.errors, ())
                self.assertEqual(report.warnings, ())

    def test_v1_states_nonempty_and_unique(self):
        empty_states = Machine([], ["0"], ["A"], "q0")
        rep_empty = Validator.validate(empty_states)
        self.assertFalse(rep_empty.is_valid)
        self.assertIn("V1", {issue.code for issue in rep_empty.errors})

        dup_states = Machine(["q0", "q0"], ["0"], ["A"], "q0")
        rep_dup = Validator.validate(dup_states)
        self.assertFalse(rep_dup.is_valid)
        self.assertIn("V1", {issue.code for issue in rep_dup.errors})

    def test_v2_input_alphabet_nonempty_and_unique(self):
        empty_inputs = Machine(["q0"], [], ["A"], "q0")
        rep_empty = Validator.validate(empty_inputs)
        self.assertFalse(rep_empty.is_valid)
        self.assertIn("V2", {issue.code for issue in rep_empty.errors})

        dup_inputs = Machine(["q0"], ["0", "0"], ["A"], "q0")
        rep_dup = Validator.validate(dup_inputs)
        self.assertFalse(rep_dup.is_valid)
        self.assertIn("V2", {issue.code for issue in rep_dup.errors})

    def test_v3_output_alphabet_nonempty_and_unique(self):
        empty_outputs = Machine(["q0"], ["0"], [], "q0")
        rep_empty = Validator.validate(empty_outputs)
        self.assertFalse(rep_empty.is_valid)
        self.assertIn("V3", {issue.code for issue in rep_empty.errors})

        dup_outputs = Machine(["q0"], ["0"], ["A", "A"], "q0")
        rep_dup = Validator.validate(dup_outputs)
        self.assertFalse(rep_dup.is_valid)
        self.assertIn("V3", {issue.code for issue in rep_dup.errors})

    def test_v4_start_state_must_belong_to_states(self):
        data = self._base_data()
        data["start_state"] = "q9"
        report = Validator.validate(machine_from_dict(data))
        self.assertFalse(report.is_valid)
        self.assertEqual([issue.code for issue in report.errors], ["V4"])

    def test_v5_transition_symbols_and_states_must_be_declared(self):
        cases = [
            ("from", "qx", "Trạng thái nguồn 'qx' không thuộc Q"),
            ("to", "qy", "Trạng thái đích 'qy' không thuộc Q"),
            ("input", "x", "Ký hiệu đầu vào 'x' không thuộc Σ"),
            ("output", "Z", "Ký hiệu đầu ra 'Z' không thuộc Γ"),
        ]
        for key, bad_value, expected_msg in cases:
            with self.subTest(field=key):
                data = self._base_data()
                data["transitions"][0][key] = bad_value
                report = Validator.validate(machine_from_dict(data))
                self.assertFalse(report.is_valid)
                self.assertIn("V5", [issue.code for issue in report.errors])
                self.assertTrue(any(expected_msg in msg for msg in report.messages))

    def test_v6_duplicate_transition_detected(self):
        data = self._base_data()
        data["transitions"].append(
            {"from": "q0", "input": "0", "to": "q0", "output": "B"}
        )
        machine = machine_from_dict(data)
        report = Validator.validate(machine)
        self.assertFalse(report.is_valid)
        self.assertEqual([issue.code for issue in report.errors], ["V6"])

    def test_qu01_missing_transitions_reported_as_warning_only(self):
        machine = load_machine(EXAMPLES / "mealy_thieu.json")
        report = Validator.validate(machine)
        self.assertTrue(report.is_valid)
        self.assertEqual(report.errors, ())
        self.assertEqual([issue.code for issue in report.warnings], ["QU01"])
        self.assertIn("(q0, 1)", report.warnings[0].message)
        self.assertIn("(q1, 1)", report.warnings[0].message)

    def test_report_messages_combines_errors_and_warnings(self):
        machine = Machine(["q0", "q1"], ["0"], ["A"], "q9")
        machine.add_transition(Transition("q0", "0", "q1", "A"))
        report = Validator.validate(machine)
        self.assertFalse(report.is_valid)
        self.assertEqual(len(report.errors), 1)
        self.assertEqual(len(report.warnings), 1)
        self.assertEqual(len(report.messages), 2)


if __name__ == "__main__":
    unittest.main()
