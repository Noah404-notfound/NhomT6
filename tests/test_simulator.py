"""Test mục 5.4: đối chiếu Simulator với máy mẫu mục 3.2 và examples/expected_outputs.json.

Chạy từ thư mục gốc: python -m unittest tests.test_simulator -v
"""
import json
import unittest
from pathlib import Path

from src.data import Machine, Step, Transition, load_machine
from src.simulator import simulate

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


class TestSimulator(unittest.TestCase):
    def test_sample_machine_hand_examples_section_3_2(self):
        machine = load_machine(EXAMPLES / "mealy_sample.json")

        # M1: 0110100 -> 0100100 (Bảng 3.2.2)
        res1 = simulate(machine, "0110100")
        self.assertTrue(res1.success)
        self.assertIsNone(res1.error)
        self.assertEqual(res1.output, "0100100")
        self.assertEqual(res1.final_state, "q0")
        self.assertEqual(
            res1.trace,
            [
                Step(1, "q0", "0", "q0", "0"),
                Step(2, "q0", "1", "q1", "1"),
                Step(3, "q1", "1", "q1", "0"),
                Step(4, "q1", "0", "q0", "0"),
                Step(5, "q0", "1", "q1", "1"),
                Step(6, "q1", "0", "q0", "0"),
                Step(7, "q0", "0", "q0", "0"),
            ],
        )

        # M2: 1111 -> 1000 (Bảng 3.2.3)
        res2 = simulate(machine, "1111")
        self.assertTrue(res2.success)
        self.assertEqual(res2.output, "1000")
        self.assertEqual(res2.final_state, "q1")
        self.assertEqual(len(res2.trace), 4)

        # M3: 101011 -> 101010 (Bảng 3.2.4)
        res3 = simulate(machine, "101011")
        self.assertTrue(res3.success)
        self.assertEqual(res3.output, "101010")
        self.assertEqual(res3.final_state, "q1")
        self.assertEqual(len(res3.trace), 6)

    def test_all_expected_outputs_cases(self):
        expected_doc = json.loads((EXAMPLES / "expected_outputs.json").read_text(encoding="utf-8"))
        for filename, group in expected_doc["machines"].items():
            machine = load_machine(EXAMPLES / filename)
            for case in group["cases"]:
                error_kind = case.get("expect_error")

                with self.subTest(file=filename, case_id=case["id"]):
                    res = simulate(machine, case["input"])
                    if error_kind == "ky_hieu_ngoai_alphabet":
                        self.assertFalse(res.success)
                        self.assertIsNotNone(res.error)
                        self.assertIn("không thuộc bảng chữ cái", res.error)
                        self.assertIn(f"vị trí {case['error_position']}", res.error)
                        self.assertEqual(res.output, case["expected_output_so_far"])
                        self.assertEqual(len(res.trace), case["expected_steps_before_error"])
                        self.assertEqual(res.final_state, machine.start_state)
                    elif error_kind == "thieu_transition":
                        self.assertFalse(res.success)
                        self.assertIsNotNone(res.error)
                        self.assertIn(f"bước {case['error_position']}", res.error)
                        self.assertEqual(res.output, case["expected_output_so_far"])
                        self.assertEqual(len(res.trace), case["expected_steps_before_error"])
                    else:
                        self.assertTrue(res.success)
                        self.assertIsNone(res.error)
                        self.assertEqual(res.output, case["expected_output"])
                        self.assertEqual(res.final_state, case["expected_final_state"])
                        self.assertEqual(len(res.trace), case["expected_steps"])

    def test_missing_transition_returns_partial_result_and_state(self):
        machine = load_machine(EXAMPLES / "mealy_thieu.json")
        res = simulate(machine, "01")
        self.assertFalse(res.success)
        self.assertEqual(res.output, "1")
        self.assertEqual(res.final_state, "q1")
        self.assertEqual(res.trace, [Step(1, "q0", "0", "q1", "1")])
        self.assertIn("bước 2", res.error)
        self.assertIn("'q1'", res.error)
        self.assertIn("'1'", res.error)

    def test_empty_input_string(self):
        machine = load_machine(EXAMPLES / "mealy_sample.json")
        res = simulate(machine, "")
        self.assertTrue(res.success)
        self.assertIsNone(res.error)
        self.assertEqual(res.output, "")
        self.assertEqual(res.final_state, "q0")
        self.assertEqual(res.trace, [])

    def test_invalid_symbol_is_rejected_before_any_transition(self):
        machine = load_machine(EXAMPLES / "mealy_ung_dung.json")
        res = simulate(machine, "ad")
        self.assertFalse(res.success)
        self.assertEqual(res.output, "")
        self.assertEqual(res.final_state, "S0")
        self.assertEqual(res.trace, [])
        self.assertIn("'d'", res.error)
        self.assertIn("vị trí 2", res.error)

    def test_multi_character_tokens_iterable(self):
        machine = Machine(
            states=["s0", "s1"],
            input_alphabet=["ab", "cd"],
            output_alphabet=["ok", "done"],
            start_state="s0",
        )
        machine.add_transition(Transition("s0", "ab", "s1", "ok"))
        machine.add_transition(Transition("s1", "cd", "s0", "done"))

        res = simulate(machine, ["ab", "cd"])
        self.assertTrue(res.success)
        self.assertEqual(res.output, "okdone")
        self.assertEqual(res.final_state, "s0")
        self.assertEqual(
            res.trace,
            [
                Step(1, "s0", "ab", "s1", "ok"),
                Step(2, "s1", "cd", "s0", "done"),
            ],
        )

        generator_result = simulate(machine, (token for token in ("ab", "cd")))
        self.assertTrue(generator_result.success)
        self.assertEqual(generator_result.output, "okdone")
        self.assertEqual(generator_result.final_state, "s0")


if __name__ == "__main__":
    unittest.main()
