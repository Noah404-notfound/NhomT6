"""Unit tests for the TV3 Validator backend and V1–V6/QU01 rules."""
import unittest

from src.data import Machine, Transition
from src.validator import Validator


class TestValidator(unittest.TestCase):
    def complete_machine(self):
        machine = Machine(["q0", "q1"], ["0", "1"], ["A", "B"], "q0")
        machine.add_transition(Transition("q0", "0", "q0", "A"))
        machine.add_transition(Transition("q0", "1", "q1", "B"))
        machine.add_transition(Transition("q1", "0", "q0", "B"))
        machine.add_transition(Transition("q1", "1", "q1", "A"))
        return machine

    def test_complete_machine_is_valid_without_warnings(self):
        report = Validator.validate(self.complete_machine())
        self.assertTrue(report.is_valid)
        self.assertEqual(report.errors, ())
        self.assertEqual(report.warnings, ())

    def test_v1_empty_or_duplicate_state_set(self):
        empty = Machine([], ["0"], ["A"], "q0")
        duplicate = Machine(["q0", "q0"], ["0"], ["A"], "q0")
        self.assertIn("V1", {issue.code for issue in Validator.validate(empty).errors})
        self.assertIn("V1", {issue.code for issue in Validator.validate(duplicate).errors})

    def test_v2_alphabet_constraints_and_transition_symbols(self):
        empty_alphabet = Machine(["q0"], [], ["A"], "q0")
        duplicate_alphabet = Machine(["q0"], ["0", "0"], ["A"], "q0")
        empty_output_alphabet = Machine(["q0"], ["0"], [], "q0")
        duplicate_output_alphabet = Machine(["q0"], ["0"], ["A", "A"], "q0")
        bad_symbols = Machine(["q0"], ["0"], ["A"], "q0")
        bad_symbols.add_transition(Transition("q0", "1", "q0", "B"))
        for machine in (empty_alphabet, duplicate_alphabet, empty_output_alphabet,
                        duplicate_output_alphabet, bad_symbols):
            self.assertIn("V2", {issue.code for issue in Validator.validate(machine).errors})

    def test_v3_start_state_must_belong_to_q(self):
        machine = Machine(["q0"], ["0"], ["A"], "q1")
        report = Validator.validate(machine)
        self.assertIn("V3", {issue.code for issue in report.errors})

    def test_v4_duplicate_state_input_pair(self):
        machine = self.complete_machine()
        self.assertFalse(machine.add_transition(Transition("q0", "0", "q1", "B")))
        report = Validator.validate(machine)
        issue = next(issue for issue in report.errors if issue.code == "V4")
        self.assertIn("(state='q0', input='0')", issue.message)

    def test_v5_transition_endpoints_must_belong_to_q(self):
        machine = Machine(["q0"], ["0"], ["A"], "q0")
        machine.add_transition(Transition("outside", "0", "also_outside", "A"))
        report = Validator.validate(machine)
        self.assertEqual(sum(issue.code == "V5" for issue in report.errors), 2)

    def test_v6_missing_pairs_are_warnings_under_qu01(self):
        machine = Machine(["q0", "q1"], ["0"], ["A"], "q0")
        machine.add_transition(Transition("q0", "0", "q1", "A"))
        report = Validator.validate(machine)
        self.assertTrue(report.is_valid)
        self.assertEqual([issue.code for issue in report.warnings], ["V6"])
        self.assertIn("QU01", report.warnings[0].message)
        self.assertIn("(q1, 0)", report.warnings[0].message)


if __name__ == "__main__":
    unittest.main()
