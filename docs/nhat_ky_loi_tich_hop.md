# Nhật ký lỗi tích hợp

| STT | Lỗi | Nguyên nhân | Cách xử lý | Module | Người phụ trách | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | `cannot import name 'simulate' from 'src.simulator'` | Nhiều khả năng thiếu `src/simulator/__init__.py` khi chép file | Chép lại đầy đủ thư mục `src` | Tích hợp | TV5 | Đã xử lý |
| 2 | Hộp thoại vẫn hiện thông báo tiếng Anh | File đã Việt hóa chưa được chép đè | Cập nhật `validator.py`, `main_window.py` | Validator, GUI | TV3, TV5 | Đã xử lý |
| 3 | Nút trên hộp thoại bị trống chữ | Bộ dịch trả về chuỗi rỗng cho chuỗi không có trong danh sách | Trả về chuỗi gốc, thêm bản dịch "Đồng ý" | GUI | TV5 | Đã xử lý |
| 4 | 4 test V5 không đạt | Test còn chờ thông báo tiếng Anh | Cập nhật `tests/test_validator.py` | Kiểm thử Validator | TV3 | Đã xử lý |
| 5 | Lỗi cú pháp JSON còn hiện tiếng Anh | `machine_io.py` còn bản cũ | Cập nhật `src/data/machine_io.py` | Dữ liệu | (nhóm điền) | Đã xử lý |
| 6 | `attempted relative import with no known parent package` | Chạy bằng `python src/gui/main.py` | Chạy bằng `python -m src.gui.main` (README mục 6.1) | Cách chạy | TV5 | Đã xử lý |
