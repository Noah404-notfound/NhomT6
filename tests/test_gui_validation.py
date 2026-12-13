
import os
import unittest
from unittest.mock import patch

os.environ["QT_QPA_PLATFORM"] = "offscreen"

from PySide6.QtWidgets import QApplication, QTableWidgetItem

from src.gui.main_window import MainWindow
from src.data import MachineFileError, machine_from_dict


class TestGUIValidation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.window = MainWindow()

        # Prevent modal dialogs from blocking automated tests.
        self.info_patcher = patch.object(
            self.window, "show_info"
        )
        self.warning_patcher = patch.object(
            self.window, "show_warning"
        )
        self.error_patcher = patch.object(
            self.window, "show_error"
        )

        self.info_patcher.start()
        self.warning_patcher.start()
        self.error_patcher.start()


    def tearDown(self):
        self.info_patcher.stop()
        self.warning_patcher.stop()
        self.error_patcher.stop()
        self.window.close()

    def fill_valid_machine(self):
        self.window.states_input.setText("q0, q1")
        self.window.input_alphabet_input.setText("0, 1")
        self.window.output_alphabet_input.setText("A, B")
        self.window.initial_state_input.setText("q0")

        self.window.transition_table.setRowCount(1)

        values = ["q0", "0", "q1", "A"]

        for column, value in enumerate(values):
            self.window.transition_table.setItem(
                0, column, QTableWidgetItem(value)
            )

    def valid_json_data(self):
        return {
            "states": ["q0", "q1"],
            "input_alphabet": ["0", "1"],
            "output_alphabet": ["A", "B"],
            "start_state": "q0",
            "transitions": [
                {
                    "from": "q0",
                    "input": "0",
                    "to": "q1",
                    "output": "A",
                }
            ],
        }

    def test_01_valid_machine_uses_shared_schema(self):
        self.fill_valid_machine()
        data = self.window.get_machine_data()

        self.assertIn("start_state", data)
        self.assertNotIn("initial_state", data)
        self.assertNotIn("input_string", data)

        self.assertEqual(
            set(data["transitions"][0].keys()),
            {"from", "input", "to", "output"},
        )

    def test_02_missing_required_field_rejected(self):
        data = self.valid_json_data()
        del data["start_state"]

        with self.assertRaises(MachineFileError):
            machine_from_dict(data)

    def test_03_valid_json_schema_accepted(self):
        machine = machine_from_dict(self.valid_json_data())

        self.assertIsNotNone(machine)

    def test_04_input_string_not_required(self):
        data = self.valid_json_data()

        self.assertNotIn("input_string", data)

        machine = machine_from_dict(data)
        self.assertIsNotNone(machine)

    def test_05_empty_transition_list_allowed(self):
        data = self.valid_json_data()
        data["transitions"] = []

        machine = machine_from_dict(data)

        self.assertIsNotNone(machine)

    def test_06_invalid_states_type_rejected(self):
        data = self.valid_json_data()
        data["states"] = "q0, q1"

        with self.assertRaises(MachineFileError):
            machine_from_dict(data)

    def test_07_invalid_transition_type_rejected(self):
        data = self.valid_json_data()
        data["transitions"] = ["invalid"]

        with self.assertRaises(MachineFileError):
            machine_from_dict(data)

    def test_08_missing_transition_key_rejected(self):
        data = self.valid_json_data()
        del data["transitions"][0]["output"]

        with self.assertRaises(MachineFileError):
            machine_from_dict(data)

    def test_09_empty_required_input_rejected(self):
        self.window.states_input.setText("")
        self.window.input_alphabet_input.setText("0")
        self.window.output_alphabet_input.setText("A")
        self.window.initial_state_input.setText("q0")

        self.assertFalse(self.window.validate_machine())
        self.window.show_error.assert_called_once()
        self.window.show_warning.assert_not_called()

    def test_11_incomplete_machine_calls_show_warning(self):
        self.fill_valid_machine()

        self.assertTrue(self.window.validate_machine())
        self.window.show_warning.assert_called_once()
        self.window.show_error.assert_not_called()
        self.window.show_info.assert_not_called()

    def test_12_complete_machine_calls_show_info(self):
        self.window.states_input.setText("q0, q1")
        self.window.input_alphabet_input.setText("0, 1")
        self.window.output_alphabet_input.setText("A, B")
        self.window.initial_state_input.setText("q0")

        rows = [
            ["q0", "0", "q1", "A"],
            ["q0", "1", "q0", "B"],
            ["q1", "0", "q0", "B"],
            ["q1", "1", "q1", "A"],
        ]
        self.window.transition_table.setRowCount(len(rows))
        for row_idx, values in enumerate(rows):
            for col_idx, value in enumerate(values):
                self.window.transition_table.setItem(
                    row_idx, col_idx, QTableWidgetItem(value)
                )

        self.assertTrue(self.window.validate_machine())
        self.window.show_info.assert_called_once()
        self.window.show_warning.assert_not_called()
        self.window.show_error.assert_not_called()

    def test_10_empty_transition_cell_rejected(self):
        self.window.states_input.setText("q0, q1")
        self.window.input_alphabet_input.setText("0")
        self.window.output_alphabet_input.setText("A")
        self.window.initial_state_input.setText("q0")

        self.window.transition_table.setRowCount(1)

        values = ["q0", "0", "q1", ""]

        for column, value in enumerate(values):
            self.window.transition_table.setItem(
                0, column, QTableWidgetItem(value)
            )

        self.assertFalse(self.window.validate_machine())
        self.window.show_error.assert_called_once()
        self.window.show_warning.assert_not_called()

    def test_11_incomplete_machine_calls_show_warning(self):
        self.fill_valid_machine()

        self.assertTrue(self.window.validate_machine())
        self.window.show_warning.assert_called_once()
        self.window.show_error.assert_not_called()
        self.window.show_info.assert_not_called()

    def test_12_complete_machine_calls_show_info(self):
        self.window.states_input.setText("q0, q1")
        self.window.input_alphabet_input.setText("0, 1")
        self.window.output_alphabet_input.setText("A, B")
        self.window.initial_state_input.setText("q0")

        rows = [
            ["q0", "0", "q1", "A"],
            ["q0", "1", "q0", "B"],
            ["q1", "0", "q0", "B"],
            ["q1", "1", "q1", "A"],
        ]
        self.window.transition_table.setRowCount(len(rows))
        for row_idx, values in enumerate(rows):
            for col_idx, value in enumerate(values):
                self.window.transition_table.setItem(
                    row_idx, col_idx, QTableWidgetItem(value)
                )

        self.assertTrue(self.window.validate_machine())
        self.window.show_info.assert_called_once()
        self.window.show_warning.assert_not_called()
        self.window.show_error.assert_not_called()


if __name__ == "__main__":
    unittest.main()
