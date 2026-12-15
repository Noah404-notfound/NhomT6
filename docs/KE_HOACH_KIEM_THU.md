# Kế hoạch kiểm thử (6.1, 6.2)

## Mục tiêu
Kiểm tra chương trình đọc đúng dữ liệu, phát hiện đúng máy sai, và cho đúng output, trạng thái cuối, trace.

## Phạm vi
Module Data, Validator, Simulator và trace do Simulator trả về. Giao diện được kiểm tra theo hai cách: các unittest kiểm tra dữ liệu nhập ở giao diện (tests/test_gui_validation.py) và việc khởi tạo cửa sổ PySide6 (tests/test_pyside.py); các thao tác thật trên giao diện chỉ được thử tay và không thuộc các test tự động.

## Phương pháp
Kiểm thử hộp đen: phân lớp tương đương (hợp lệ / không hợp lệ) và giá trị biên (chuỗi rỗng, 1 ký hiệu, chuỗi dài, máy 1 trạng thái, không có cung).
Kết quả mong đợi được xác định trước khi chạy; các case SIM của máy mẫu được đối chiếu theo dữ liệu trong examples/expected_outputs.json.
Đạt khi kết quả thực tế khớp kết quả mong đợi. Tỷ lệ đạt = số đạt / tổng số x 100%.

## Cách tính tay (ví dụ TRC01, máy mealy_sample, input 0110)
| Bước | Trạng thái | Input | Trạng thái kế | Output |
|---|---|---|---|---|
| 1 | q0 | 0 | q0 | 0 |
| 2 | q0 | 1 | q1 | 1 |
| 3 | q1 | 1 | q1 | 0 |
| 4 | q1 | 0 | q0 | 0 |

Output 0100, trạng thái cuối q0.

## Dữ liệu và cách chạy
Bộ B (kiểm thử theo đặc tả) nằm ở tests/test_cases.json (mã, nhóm, mô tả, máy, input, kết quả mong đợi). Lệnh chạy từ thư mục gốc:
`python tests/run_tests.py <nhãn>` (ví dụ `truoc_sua`, `sau_cap_nhat_ma_quy_tac`). Mỗi lần chạy tạo một file CSV mới trong tests/results/, ghi môi trường, mã commit và kết quả từng case; chương trình thoát với mã 0 khi đạt toàn bộ, mã 1 nếu có case không đạt.
Bộ A (unittest của nhóm): `python -m unittest discover -s tests -v` (cần PySide6 cho các test giao diện). Đối chiếu với JFLAP: `python tests/compare_jflap.py`. Đo thời gian: `python -m tests.benchmark_time`.
Kết quả và môi trường chạy được lưu trong tests/results/.
