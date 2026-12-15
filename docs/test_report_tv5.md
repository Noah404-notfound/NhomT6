# NhomT6 – Integrated Test Report

## 1. Mục tiêu

Kiểm tra khả năng tạo giao diện PySide6, xử lý dữ liệu Mealy Machine theo JSON schema dùng chung và xác thực dữ liệu đầu vào trên GUI.

## 2. Môi trường kiểm thử

- Python: 3.11.9
- PySide6: 6.12.1
- Framework: `unittest`
- Execution mode: Qt offscreen
- Operating System: Windows

## 3. Phạm vi kiểm thử

| Test ID | Nội dung | Module |
|---|---|---|
| TC01 | GUI tạo dữ liệu theo JSON schema dùng chung | GUI |
| TC02 | Từ chối dữ liệu thiếu trường bắt buộc | Data |
| TC03 | Chấp nhận JSON schema hợp lệ | Data |
| TC04 | Không yêu cầu trường input_string trong Machine JSON | Data |
| TC05 | Chấp nhận danh sách transition rỗng ở bước kiểm tra định dạng | Data |
| TC06 | Từ chối kiểu dữ liệu states không hợp lệ | Data |
| TC07 | Từ chối phần tử transition không đúng kiểu | Data |
| TC08 | Từ chối transition thiếu trường bắt buộc | Data |
| TC09 | GUI từ chối dữ liệu đầu vào bắt buộc bị bỏ trống | GUI Validation |
| TC10 | GUI từ chối ô output trong transition bị bỏ trống | GUI Validation |
| TC11 | GUI cảnh báo khi máy thiếu chuyển trạng thái | GUI Validation |
| TC12 | GUI thông báo thành công khi máy đầy đủ | GUI Validation |
| TC13 | Mỗi lần bấm Chạy từng bước thêm một bước | GUI Step |
| TC14 | Kết thúc đúng ở bước cuối | GUI Step |
| TC15 | Sửa chuỗi đầu vào đặt lại chế độ từng bước | GUI Step |
| TC16 | Báo thiếu chuyển trạng thái ở lần bấm kế tiếp | GUI Step |
| TC17 | Báo ngay ký hiệu đầu vào không hợp lệ | GUI Step |
| TC18 | Nút Mô phỏng hủy chế độ từng bước | GUI Step |

**Lưu ý:** TC01–TC18 là các trường hợp kiểm thử liên quan đến GUI và Data API. Bảng kết quả tổng hợp bên dưới bao gồm toàn bộ 63 test của dự án, bao gồm cả Validator, Simulator và PySide6 GUI.

## 4. Kết quả kiểm thử

Kết quả chạy toàn bộ test suite:

```text
Ran 63 tests

OK
```

| Nhóm kiểm thử | Số lượng | Passed | Failed |
|---|---:|---:|---:|
| Data | 16 | 16 | 0 |
| Validator | 9 | 9 | 0 |
| Simulator | 6 | 6 | 0 |
| GUI Validation | 12 | 12 | 0 |
| GUI Step | 6 | 6 | 0 |
| PySide6 GUI | 1 | 1 | 0 |
| Trace contract | 3 | 3 | 0 |
| NFR03, NFR04 (test_nfr) | 10 | 10 | 0 |
| **Tổng cộng** | **63** | **63** | **0** |

## 5. Lệnh thực thi

```powershell
python -m unittest discover -s tests -v
```

## 6. Nhận xét

- Các test Data xác nhận việc đọc, kiểm tra cấu trúc và xử lý JSON theo schema dùng chung.
- Các test Validator xác nhận các luật V1–V6 và cảnh báo thiếu chuyển trạng thái QU01.
- Các test Simulator xác nhận những trường hợp mô phỏng đầu vào, xử lý ký hiệu không hợp lệ và transition bị thiếu.
- Các test GUI Validation xác nhận dữ liệu đầu vào được kiểm tra trước khi xử lý.
- Test PySide6 xác nhận cửa sổ GUI có thể được khởi tạo trong chế độ offscreen.
- Toàn bộ 63 test đều vượt qua.

## 7. Giới hạn kiểm thử

- Chưa có bộ test tự động bao phủ đầy đủ thao tác tương tác Open JSON, Save JSON, Simulate trên GUI.
- Chưa kiểm thử tự động toàn bộ luồng đầu-cuối từ nhập dữ liệu trên giao diện đến kết quả mô phỏng.
- Kết quả kiểm thử GUI offscreen không thay thế việc kiểm tra giao diện thực tế trên môi trường desktop.
