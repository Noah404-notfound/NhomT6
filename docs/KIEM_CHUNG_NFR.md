# Kiểm chứng yêu cầu phi chức năng NFR02, NFR03, NFR04

Chạy lại các kiểm chứng tự động: `python -m unittest tests.test_nfr -v` và `python -m flake8 src tests` (cần `pip install flake8`).

## NFR04 – Bảo trì (kiểm chứng bằng công cụ và test)

| Tiêu chí | Cách kiểm | Kết quả |
|---|---|---|
| Mã chia module | Có đủ `src/data` (models, machine_io), `src/validator`, `src/simulator`, `src/gui` | Đạt (`test_expected_modules_exist`) |
| Mô phỏng không phụ thuộc giao diện | Phân tích cú pháp (AST): không module lõi nào import PySide6 hoặc `src.gui`; chạy nạp máy, kiểm tra, mô phỏng khi PySide6 bị chặn | Đạt (2 test) |
| Có chú thích | Mọi lớp và hàm của `src/data`, `src/validator`, `src/simulator` đều có docstring | 21/21 (`test_every_core_class_and_function_has_docstring`) |
| Tên rõ nghĩa, mã gọn | `flake8` (giới hạn 125 ký tự/dòng, cấu hình trong `.flake8`) | 0 cảnh báo |
| Độ phức tạp | `radon cc`: độ phức tạp chu trình trung bình 3,18 (hạng A) trên 50 khối; hai hàm hạng C: `Validator.validate` (15) và `machine_from_dict` (12) | Chấp nhận được; hai hàm này là các hàm kiểm tra nhiều luật |

## NFR03 – Xử lý lỗi (kiểm chứng bằng test)

| Tiêu chí | Cách kiểm | Kết quả |
|---|---|---|
| Không ngoại lệ chưa xử lý ở tầng dữ liệu | 1500 biến thể sai ngẫu nhiên (hạt giống cố định) của các máy mẫu: chỉ nhận được máy hoặc `MachineFileError` có thông báo | Đạt |
| File hỏng | File rỗng, không phải JSON, JSON cắt ngang, lồng sâu 100 000 tầng, nhị phân, BOM sai, không tồn tại, là thư mục | Đạt: đều thành `MachineFileError` |
| Validator và Simulator không ném ngoại lệ | Chạy trên mọi máy mà tầng dữ liệu chấp nhận; 200 chuỗi ngẫu nhiên (kể cả ký hiệu ngoài Σ) cho mỗi máy mẫu | Đạt |
| Thông báo nêu nguyên nhân và vị trí | Kiểm nội dung: ký hiệu và vị trí ngoài Σ; trạng thái và bước thiếu cung; tên trạng thái trùng, q0 sai, trạng thái đích sai; cặp (trạng thái, ký hiệu) trùng cung | Đạt |

Phạm vi: các test trên kiểm tầng dữ liệu, Validator và Simulator. Tầng giao diện chỉ có test dữ liệu nhập (`test_gui_validation.py`) và bắt ngoại lệ không lường trước ở `show_unexpected_error`; các thao tác khác trên giao diện vẫn phải thử tay.

## NFR02 – Dễ sử dụng (cần người thật, chưa làm tự động được)

Yêu cầu: người chưa từng dùng khai báo và chạy được máy mẫu chỉ bằng README. Cách làm, khoảng 15 phút:

1. Chọn một người chưa từng dùng chương trình (bạn cùng lớp hoặc thành viên không làm phần giao diện), dùng máy chưa cài gì của dự án. Cách này cũng kiểm luôn NFR05.
2. Chỉ đưa gói nộp. Không hướng dẫn thêm, không đứng cạnh chỉ.
3. Giao việc: cài môi trường theo README; chạy `python -m src.gui.main`; mở `examples/mealy_sample.json`; nhấn Validate; nhập `0110`; nhấn Simulate; đọc output và trạng thái cuối.
4. Ghi vào bảng dưới.

| Người thử | Máy, hệ điều hành, Python | Thời gian hoàn thành | Số lần phải hỏi | Chỗ bị kẹt (nếu có) | Kết luận |
|---|---|---|---|---|---|
| | | | | | |

Tiêu chí đạt đề xuất: hoàn thành không cần hỏi trong 15 phút. Nếu có chỗ kẹt thì sửa README rồi thử lại, hoặc ghi vào mục hạn chế.

### Chạy thử các bước README trong môi trường sạch (không thay cho người dùng thật)

Để phát hiện lỗi README trước khi nhờ người thử, các bước README đã được chạy lại từ gói nộp trong một môi trường ảo mới (Linux, Python 3.12.3, chưa cài gì của dự án):

| Bước README | Kết quả |
|---|---|
| 5.2–5.4: tạo `.venv`, `pip install -r requirements.txt` | Cài được PySide6 6.12.1 |
| 6.1: `python -m src.gui.main` (không màn hình, QT_QPA_PLATFORM=offscreen) | Cửa sổ khởi chạy, không thoát lỗi |
| 7.5: sáu máy trong bảng demo với chuỗi thử trong README | 6/6 khớp kết quả README; `mealy_thieu.json` dừng ở bước 2 như README mô tả |
| 9.1: chạy toàn bộ unittest | Đạt |

Phát hiện: README nói hỗ trợ Linux và macOS nhưng chỉ có lệnh kích hoạt môi trường ảo cho PowerShell; đã bổ sung lệnh `source .venv/bin/activate` ở mục 5.3.

Giới hạn: đây là người chạy đã biết dự án, không đo được chỗ người mới bị kẹt, và không chạy bằng Windows hay Python 3.11. Vì vậy kết luận NFR02 vẫn là chưa kiểm chứng với người dùng thật; bảng bên trên cần một người thật điền.
