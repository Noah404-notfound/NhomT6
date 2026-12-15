
import os
import unittest

os.environ["QT_QPA_PLATFORM"] = "offscreen"

from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout


class TestPySide6(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_window_creation(self):
        window = QWidget()
        window.setWindowTitle("NhomT6 - PySide6 Test")
        window.resize(500, 300)

        layout = QVBoxLayout()
        layout.addWidget(
            QLabel("PySide6 GUI hoạt động thành công!")
        )
        window.setLayout(layout)

        window.show()
        self.app.processEvents()

        self.assertTrue(window.isVisible())
        self.assertEqual(
            window.windowTitle(),
            "NhomT6 - PySide6 Test"
        )
        self.assertEqual(
            window.size().width(),
            500
        )

        window.close()
        self.app.processEvents()


if __name__ == "__main__":
    unittest.main()
