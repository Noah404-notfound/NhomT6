"""Kiểm thử độc lập hợp đồng trace của Simulator (mục 5.4)."""
import unittest
from pathlib import Path

from src.data import load_machine
from src.simulator import simulate


EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


class TestTraceContract(unittest.TestCase):
    def test_success_trace_is_contiguous_and_reconstructs_output(self):
        machine = load_machine(EXAMPLES / "mealy_sample.json")
        result = simulate(machine, "0110100")

        self.assertTrue(result.success)
        self.assertEqual([step.step for step in result.trace], list(range(1, 8)))
        self.assertEqual(result.trace[0].current_state, machine.start_state)
        self.assertEqual(result.trace[-1].next_state, result.final_state)
        self.assertEqual(
            "".join(step.output_symbol for step in result.trace), result.output
        )
        for previous, current in zip(result.trace, result.trace[1:]):
            self.assertEqual(previous.next_state, current.current_state)

    def test_missing_transition_trace_is_a_valid_prefix(self):
        machine = load_machine(EXAMPLES / "mealy_thieu.json")
        result = simulate(machine, "01")

        self.assertFalse(result.success)
        self.assertEqual(len(result.trace), 1)
        self.assertEqual(result.trace[0].step, 1)
        self.assertEqual(result.trace[0].next_state, result.final_state)
        self.assertEqual(result.output, result.trace[0].output_symbol)
        self.assertIn("bước 2", result.error)

    def test_invalid_symbol_has_no_partial_trace_or_output(self):
        machine = load_machine(EXAMPLES / "mealy_ung_dung.json")
        result = simulate(machine, "ad")

        self.assertFalse(result.success)
        self.assertEqual(result.trace, [])
        self.assertEqual(result.output, "")
        self.assertEqual(result.final_state, machine.start_state)
        self.assertIn("vị trí 2", result.error)


if __name__ == "__main__":
    unittest.main()
