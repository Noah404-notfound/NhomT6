
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

# Run Qt without opening a visible window.
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

PROJECT_ROOT = Path(__file__).resolve().parents[1]
GUI_PATH = PROJECT_ROOT / "src" / "gui"

sys.path.insert(0, str(GUI_PATH))

from PySide6.QtWidgets import (
    QApplication,
    QMessageBox,
    QTableWidgetItem,
)

from main_window import MainWindow


class TestGUIValidation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(sys.argv)

    def setUp(self):
        self.window = MainWindow()

        # Prevent popup dialogs from blocking automated tests.
        self.warning_mock = patch.object(
            QMessageBox, "warning"
        ).start()

        self.info_mock = patch.object(
            QMessageBox, "information"
        ).start()

    def tearDown(self):
        patch.stopall()
        self.window.close()

    def set_valid_data(self):
        """Prepare a valid Mealy machine."""

        self.window.states_input.setText("q0, q1")
        self.window.input_alphabet_input.setText("0, 1")
        self.window.output_alphabet_input.setText("A, B")
        self.window.initial_state_input.setText("q0")
        self.window.input_string.setText("0101")

        table = self.window.transition_table
        table.setRowCount(1)

        values = ["q0", "0", "q1", "A"]

        for column, value in enumerate(values):
            table.setItem(
                0, column, QTableWidgetItem(value)
            )

    def assert_validation_error(self):
        self.window.validate_machine()
        self.warning_mock.assert_called_once()

    # 01. Valid machine
    def test_01_valid_machine(self):
        self.set_valid_data()

        self.window.validate_machine()

        self.info_mock.assert_called_once()
        self.warning_mock.assert_not_called()

    # 02. Missing required fields
    def test_02_missing_required_fields(self):
        fields = [
            self.window.states_input,
            self.window.input_alphabet_input,
            self.window.output_alphabet_input,
            self.window.initial_state_input,
        ]

        for field in fields:
            with self.subTest(field=field):
                self.set_valid_data()
                field.setText("")
                self.assert_validation_error()
                self.warning_mock.reset_mock()

    # 03. Duplicate symbols
    def test_03_duplicate_symbols(self):
        self.set_valid_data()
        self.window.states_input.setText("q0, q1, q0")

        self.assert_validation_error()

    # 04. Initial state does not belong to Q
    def test_04_invalid_initial_state(self):
        self.set_valid_data()
        self.window.initial_state_input.setText("q9")

        self.assert_validation_error()

    # 05. No transition rows
    def test_05_no_transitions(self):
        self.set_valid_data()
        self.window.transition_table.setRowCount(0)

        self.assert_validation_error()

    # 06. Transition has an empty cell
    def test_06_incomplete_transition(self):
        self.set_valid_data()
        self.window.transition_table.setItem(
            0, 2, QTableWidgetItem("")
        )

        self.assert_validation_error()

    # 07. Current state does not belong to Q
    def test_07_invalid_current_state(self):
        self.set_valid_data()
        self.window.transition_table.setItem(
            0, 0, QTableWidgetItem("q9")
        )

        self.assert_validation_error()

    # 08. Next state does not belong to Q
    def test_08_invalid_next_state(self):
        self.set_valid_data()
        self.window.transition_table.setItem(
            0, 2, QTableWidgetItem("q9")
        )

        self.assert_validation_error()

    # 09. Input symbol does not belong to Sigma
    def test_09_invalid_input_symbol(self):
        self.set_valid_data()
        self.window.transition_table.setItem(
            0, 1, QTableWidgetItem("2")
        )

        self.assert_validation_error()

    # 10. Output symbol does not belong to Gamma
    def test_10_invalid_output_symbol(self):
        self.set_valid_data()
        self.window.transition_table.setItem(
            0, 3, QTableWidgetItem("C")
        )

        self.assert_validation_error()

    # 11. Duplicate (current_state, input) pair
    def test_11_duplicate_transition(self):
        self.set_valid_data()

        table = self.window.transition_table
        table.setRowCount(2)

        values = ["q0", "0", "q1", "B"]

        for column, value in enumerate(values):
            table.setItem(
                1, column, QTableWidgetItem(value)
            )

        self.assert_validation_error()

    # 12. Empty input string (epsilon)
    def test_12_empty_input_string(self):
        self.set_valid_data()
        self.window.input_string.setText("")

        self.window.validate_machine()

        self.info_mock.assert_called_once()
        self.warning_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
