import unittest

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
)


class TestPySide(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_pyside_window_creation(self):
        window = QWidget()
        window.setWindowTitle("NhomT6 - PySide6 Test")
        window.resize(500, 300)

        layout = QVBoxLayout()
        label = QLabel("PySide6 GUI hoạt động thành công!")
        layout.addWidget(label)
        window.setLayout(layout)

        window.show()
        self.app.processEvents()

        self.assertEqual(window.windowTitle(), "NhomT6 - PySide6 Test")
        self.assertEqual(label.text(), "PySide6 GUI hoạt động thành công!")
        self.assertTrue(window.isVisible())

        window.close()
        self.app.processEvents()


if __name__ == "__main__":
    unittest.main()
