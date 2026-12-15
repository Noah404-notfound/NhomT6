"""Kiểm thử nút Chạy từng bước trên giao diện."""
import os
import unittest
from unittest.mock import patch

os.environ["QT_QPA_PLATFORM"] = "offscreen"

from PySide6.QtWidgets import QApplication, QTableWidgetItem

from src.gui.main_window import MainWindow


class TestGUIStep(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.window = MainWindow()

        # Thay các hộp thoại để test không bị chặn.
        for name in ("show_info", "show_warning", "show_error"):
            patcher = patch.object(self.window, name)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.addCleanup(self.window.close)

        self.window.states_input.setText("q0, q1")
        self.window.input_alphabet_input.setText("0, 1")
        self.window.output_alphabet_input.setText("A, B")
        self.window.initial_state_input.setText("q0")
        self.fill_table([
            ["q0", "0", "q1", "A"],
            ["q0", "1", "q0", "B"],
            ["q1", "0", "q0", "B"],
            ["q1", "1", "q1", "A"],
        ])

    def fill_table(self, rows):
        table = self.window.transition_table
        table.setRowCount(len(rows))
        for row, values in enumerate(rows):
            for column, value in enumerate(values):
                table.setItem(row, column, QTableWidgetItem(value))

    def click(self, text=None):
        if text is not None:
            self.window.input_string.setText(text)
        self.window.step_button.click()

    def assert_progress(self, rows, button):
        self.assertEqual(self.window.trace_table.rowCount(), rows)
        self.assertEqual(self.window.step_button.text(), button)

    def test_each_click_adds_one_step(self):
        self.click("010")
        self.assert_progress(1, "Bước tiếp theo")
        self.click()
        self.assert_progress(2, "Bước tiếp theo")
        self.window.show_info.assert_not_called()

    def test_last_step_finishes(self):
        self.click("01")
        self.click()
        self.assert_progress(2, "Chạy từng bước")
        self.assertEqual(
            self.window.output_display.toPlainText(),
            "Đầu ra: AA\nTrạng thái cuối: q1",
        )
        self.window.show_info.assert_called_once()

    def test_editing_input_resets_stepping(self):
        self.click("010")
        self.window.input_string.setText("11")
        self.assert_progress(0, "Chạy từng bước")
        self.assertEqual(self.window.output_display.toPlainText(), "")

    def test_missing_transition_reported_on_next_click(self):
        self.fill_table([["q0", "0", "q1", "A"]])
        self.click("00")
        self.assert_progress(1, "Bước tiếp theo")
        self.window.show_error.assert_not_called()
        self.click()
        self.assert_progress(1, "Chạy từng bước")
        self.window.show_error.assert_called_once()

    def test_invalid_symbol_reported_immediately(self):
        self.click("0x")
        self.assert_progress(0, "Chạy từng bước")
        self.window.show_error.assert_called_once()

    def test_simulate_button_cancels_stepping(self):
        self.click("010")
        self.window.simulate_button.click()
        self.assert_progress(3, "Chạy từng bước")


if __name__ == "__main__":
    unittest.main()
