# Tầng dữ liệu `src/data` (mục 5.2) – hướng dẫn cho TV3, TV4, TV5

## Ghép vào repo
Các thư mục `src/data/`, `tests/`, `examples/`, `docs/` có cùng cấu trúc với repo gốc. Không cần cài thêm thư viện: chỉ dùng thư viện chuẩn Python.

## Kiểm tra
Từ thư mục gốc repo: `python -m unittest tests.test_data -v` → phải báo `Ran 16 tests ... OK` (đã chạy đạt trên Python 3.11, 3.12 và 3.13; nhóm dùng 3.11.9). Không dùng `unittest discover`, vì `tests/test_pyside.py` mở giao diện.

## Định dạng JSON (theo mục 3.3 của báo cáo)
Năm trường: `states`, `input_alphabet`, `output_alphabet`, `start_state`, `transitions`; mỗi cung có bốn khóa `from`, `input`, `to`, `output`. Trường thừa (ví dụ `input_string` do giao diện lưu kèm) được bỏ qua, không gây lỗi.

Giao diện (TV5) phải lưu và mở đúng định dạng này, hoặc gọi thẳng `load_machine` / `save_machine`. Không dùng các tên `initial_state`, `current_state`, `next_state`.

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
- `Machine.states`, `input_alphabet`, `output_alphabet` là **list** (giữ nguyên để Validator phát hiện trùng – V1). Simulator nên dựng `set(m.input_alphabet)` **một lần trước vòng lặp** nếu cần kiểm tra ký hiệu ∈ Σ, để mỗi bước vẫn O(1).
- Cung khai báo trùng khóa `(from, input)` KHÔNG bị ghi đè: cung đầu nằm trong `m.transitions`, các cung sau nằm trong `m.duplicates` → Validator báo V4 từ `m.duplicates`.
- `load_machine` không kiểm tra V1–V6 (ví dụ máy thiếu transition vẫn nạp được, xem `examples/mealy_thieu.json`). Validator không được giả định dữ liệu đã sạch.
- `SimulationResult.success = False` và `error` có nội dung khi mô phỏng dừng giữa chừng (thiếu cung theo QU02/QU04). Việc `Step.step` đánh số từ 1 hay từ 0 do Simulator quyết định; báo cáo (bảng 2.2.2) đánh số từ 1.
- `examples/expected_outputs.json`: kết quả mong đợi tính tay của các máy mẫu, dùng làm dữ liệu cho bộ test và đối chiếu JFLAP. Kịch bản U8 (ký hiệu ngoài Σ): chương trình **kiểm tra input trước khi chạy** (không chạy bước nào, không có output). Simulator của TV4 đã làm đúng như vậy.

## Đo thời gian (mục 6.4)
`python -m tests.benchmark_time`. Script tự dùng `src.simulator.simulate` của TV4 nếu import được (nếu không thì dùng bản tham chiếu tạm và in cảnh báo). Chạy được cả `python -m tests.benchmark_time` lẫn `python tests/benchmark_time.py`. Số đo phụ thuộc máy, nên chạy lại trên máy của nhóm trước khi đưa vào mục 6.4.
