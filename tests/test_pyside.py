import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("NhomT6 - PySide6 Test")
window.resize(500, 300)

layout = QVBoxLayout()
layout.addWidget(QLabel("PySide6 GUI hoạt động thành công!"))
window.setLayout(layout)

window.show()
sys.exit(app.exec())
