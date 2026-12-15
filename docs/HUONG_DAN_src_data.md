# Tầng dữ liệu `src/data` (mục 5.2) – hướng dẫn cho TV4, TV5

## Ghép vào repo
Chép đè các thư mục `src/data/`, `tests/test_data.py`, `tests/benchmark_time.py`, `examples/` vào repo gốc (cùng cấu trúc thư mục). Không cần cài thêm thư viện: chỉ dùng thư viện chuẩn Python.

## Kiểm tra
Từ thư mục gốc repo: `python -m unittest tests.test_data -v` → phải báo `Ran 15 tests ... OK` (đã chạy đạt trên Python 3.11.15 và 3.12.3; nhóm dùng 3.11.9 nên TV1 nên chạy lại một lần trên đúng bản này trước khi ghi con số phiên bản vào báo cáo).

## Cách dùng
```python
from src.data import load_machine, save_machine, MachineFileError, Machine, Transition, Step, SimulationResult

try:
    m = load_machine("examples/mealy_sample.json")   # chỉ kiểm tra ĐỊNH DẠNG file
except MachineFileError as e:
    print(e)                                          # thông báo tiếng Việt, nêu nguyên nhân và vị trí

t = m.find("q0", "1")      # Transition hoặc None nếu thiếu cung; O(1) trung bình
```

## Lưu ý khi viết Validator / Simulator
- `Machine.states`, `input_alphabet`, `output_alphabet` là **list** (giữ nguyên để Validator phát hiện trùng – V1, V2). Simulator nên dựng `set(m.input_alphabet)` **một lần trước vòng lặp** nếu cần kiểm tra ký hiệu ∈ Σ, để mỗi bước vẫn O(1).
- Cung khai báo trùng khóa `(from, input)` KHÔNG bị ghi đè: cung đầu nằm trong `m.transitions`, các cung sau nằm trong `m.duplicates` → Validator báo V4 từ `m.duplicates`.
- `load_machine` không kiểm tra V1–V6 (ví dụ máy thiếu transition vẫn nạp được, xem `examples/mealy_thieu.json`).
- `SimulationResult.success = False` và `error` có nội dung khi mô phỏng dừng giữa chừng (thiếu cung theo QU04). Trường `Step.step` do Simulator đặt; báo cáo đánh số từ 1 (như bảng 2.2.2), nên Simulator cũng nên đánh số từ 1.
- `examples/expected_outputs.json`: kết quả mong đợi tính tay của các máy mẫu, dùng làm dữ liệu cho bộ test và đối chiếu JFLAP. Kịch bản U8 (ký hiệu ngoài Σ) giả định chương trình **kiểm tra input trước khi chạy** (không chạy bước nào, không có output); nếu Simulator làm khác thì sửa U8.

## Đo thời gian (mục 6.4)
`python tests/benchmark_time.py` từ thư mục gốc repo. Khi chưa có `src/simulator`, script đo bộ mô phỏng tham chiếu và in rõ điều đó; số liệu này không được ghi vào báo cáo như số liệu của Simulator nhóm. Khi TV4 có hàm `simulate(machine, text)` trong `src/simulator`, script tự dùng nó.
