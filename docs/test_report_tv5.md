# TV5 – GUI Validation Test Report

## 1. Mục tiêu

Kiểm tra các chức năng kiểm tra dữ liệu cơ bản của giao diện Mealy Machine Simulator.

## 2. Môi trường kiểm thử

- Python: 3.11.9
- PySide6: 6.12.1
- Framework: unittest
- Execution mode: Qt offscreen

## 3. Kết quả

| Test ID | Nội dung | Kết quả |
|---|---|---|
| TC01 | Dữ liệu máy Mealy hợp lệ | PASS |
| TC02 | Thiếu trường bắt buộc | PASS |
| TC03 | Trùng ký hiệu | PASS |
| TC04 | Initial state không thuộc Q | PASS |
| TC05 | Không có transition | PASS |
| TC06 | Transition thiếu trường | PASS |
| TC07 | Current state không thuộc Q | PASS |
| TC08 | Next state không thuộc Q | PASS |
| TC09 | Input không thuộc Σ | PASS |
| TC10 | Output không thuộc Γ | PASS |
| TC11 | Trùng cặp (current_state, input) | PASS |
| TC12 | Chuỗi đầu vào rỗng ε | PASS |

## 4. Tổng kết

- Tổng số test: 12
- Passed: 12
- Failed: 0
- Errors: 0
- Thời gian thực thi: 0.106 giây

Tất cả 12 trường hợp kiểm thử validation cơ bản của GUI đều vượt qua.

## 5. Phạm vi chưa kiểm thử

- Tích hợp Validator TV3.
- Tích hợp Simulator TV4.
- Kiểm thử mô phỏng đầu-cuối.
- Kiểm thử tính đầy đủ của bảng chuyển trạng thái.