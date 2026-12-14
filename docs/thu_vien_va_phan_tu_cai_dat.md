# Thư viện sử dụng và phần nhóm tự cài đặt

## 1. Thư viện bên ngoài

| Thư viện | Phiên bản | Dùng để làm gì |
|---|---|---|
| PySide6 | 6.12.1 | Xây dựng giao diện đồ họa (cửa sổ, ô nhập, bảng, hộp thoại) |
| PySide6_Essentials, PySide6_Addons, shiboken6 | 6.12.1 | Thành phần đi kèm PySide6 |
| PySide6_Pdf, PySide6_WebEngine | 6.12.1.140 | Có trong `requirements-lock.txt`, mã nguồn không gọi trực tiếp |

## 2. Thư viện chuẩn của Python

| Thư viện | Dùng để làm gì |
|---|---|
| `json` | Phân tích và ghi văn bản JSON |
| `pathlib` | Xử lý đường dẫn file |
| `dataclasses` | Khai báo cấu trúc dữ liệu |
| `collections.abc` | Khai báo kiểu `Iterable` cho hàm mô phỏng |
| `unittest` | Kiểm thử tự động |
| `sys`, `os`, `time`, `statistics`, `tempfile` | Khởi chạy chương trình, thiết lập test, đo thời gian, tạo file tạm khi test |

## 3. Phần nhóm tự cài đặt

Không dùng thư viện ngoài nào cho thuật toán máy Mealy.

| Phần | File | Nội dung |
|---|---|---|
| Cấu trúc dữ liệu | `src/data/models.py` | `Machine`, `Transition`, `Step`, `SimulationResult`; tra chuyển trạng thái bằng `dict` |
| Đọc, ghi file | `src/data/machine_io.py` | Kiểm tra định dạng JSON và báo lỗi (dùng `json` để phân tích) |
| Validator | `src/validator/validator.py` | Các luật V1–V6 và cảnh báo QU01 |
| Simulator | `src/simulator/engine.py` | Mô phỏng từng ký hiệu, xử lý ký hiệu sai và thiếu chuyển trạng thái |
| Bảng vết (trace) | `src/simulator/engine.py`, `src/gui/main_window.py` | Tạo danh sách `Step` và hiển thị lên bảng |
| Giao diện | `src/gui/` | Bố cục, mở/lưu file, mô phỏng một lần hoặc từng bước (dùng widget của PySide6) |
| Kiểm thử | `tests/` | Test cho dữ liệu, Validator, Simulator và giao diện |
