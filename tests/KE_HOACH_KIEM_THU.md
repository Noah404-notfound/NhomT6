# Kế hoạch kiểm thử (6.1, 6.2)

## Mục tiêu
Kiểm tra chương trình đọc đúng dữ liệu, phát hiện đúng máy sai, và cho đúng output, trạng thái cuối, trace.

## Phạm vi
Module Data, Validator, Simulator và trace do Simulator trả về. Giao diện được thử tay riêng.

## Phương pháp
Kiểm thử hộp đen: phân lớp tương đương (hợp lệ / không hợp lệ) và giá trị biên (chuỗi rỗng, 1 ký hiệu, chuỗi dài, máy 1 trạng thái, không có cung).
Kết quả mong đợi được tính trước khi chạy; các case SIM của máy mẫu lấy từ examples/expected_outputs.json (TV1 tính tay).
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
Test nằm ở tests/test_cases.json (mã, nhóm, mô tả, máy, input, kết quả mong đợi).
Lệnh: `python tests/run_tests.py truoc_sua`, sau khi sửa lỗi: `python tests/run_tests.py sau_sua`.
Kết quả và môi trường chạy được lưu trong tests/results/.
