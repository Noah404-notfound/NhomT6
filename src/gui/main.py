import sys

from PySide6.QtCore import QTranslator
from PySide6.QtWidgets import QApplication
from .main_window import MainWindow


# Qt không có sẵn bản dịch tiếng Việt cho menu chuột phải nên tự khai báo ở đây.
QT_TEXTS = {
    "OK": "Đồng ý",
    "&OK": "Đồng ý",
    "&Undo": "Hoàn tác",
    "&Redo": "Làm lại",
    "Cu&t": "Cắt",
    "&Copy": "Sao chép",
    "Copy &Link Location": "Sao chép liên kết",
    "&Paste": "Dán",
    "Delete": "Xóa",
    "Select All": "Chọn tất cả",
    "Scroll here": "Cuộn đến đây",
    "Top": "Lên đầu",
    "Bottom": "Xuống cuối",
    "Page up": "Lên một trang",
    "Page down": "Xuống một trang",
    "Scroll up": "Cuộn lên",
    "Scroll down": "Cuộn xuống",
}


class VietnameseTranslator(QTranslator):
    def translate(self, context, source_text, disambiguation=None, n=-1):
        # Phải trả về chữ gốc: chuỗi rỗng sẽ làm mất chữ trên nút, phím tắt.
        return QT_TEXTS.get(source_text, source_text)

    def isEmpty(self):
        return False


def main():
    app = QApplication(sys.argv)

    translator = VietnameseTranslator(app)
    app.installTranslator(translator)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
