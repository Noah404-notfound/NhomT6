# Tầng mô phỏng `src/simulator` (mục 5.4) – hướng dẫn tích hợp cho TV5

## 1. Cách import và gọi hàm

```python
from src.simulator import simulate
```

Hàm chính:

```python
result = simulate(machine, input_symbols)
```

- `machine`: đối tượng `Machine` (từ `src.data.models`), **đã được Validator của TV3 kiểm tra** (không có lỗi V1–V5; máy thiếu chuyển trạng thái chỉ bị cảnh báo V6/QU01 và vẫn mô phỏng được, Simulator dừng ở cặp bị thiếu).
- `input_symbols`:
  - Truyền `str` nếu mỗi ký hiệu đầu vào là 1 ký tự (ví dụ `"0110100"`, `""`).
  - Truyền `list[str]` (hoặc `Iterable[str]`) nếu mỗi token có nhiều ký tự (ví dụ `["tok1", "tok2"]`).
  - Hàm tự kiểm tra toàn bộ ký hiệu thuộc `machine.input_alphabet` ($\Sigma$) trước khi thực hiện transition. Giao diện có thể kiểm tra sớm để báo lỗi thuận tiện hơn, nhưng vẫn phải xử lý `result.success == False`.

## 2. Đọc kết quả trả về (`SimulationResult`)

Hàm luôn trả về một `SimulationResult` với 5 thuộc tính:

- `result.success` (`bool`): `True` nếu đọc hết input; `False` khi input có ký hiệu ngoài $\Sigma$ hoặc khi dừng giữa chừng do thiếu transition (QU02, QU04).
- `result.output` (`str`): chuỗi output đã ghép theo thứ tự các bước đã chạy (nếu dừng giữa chừng là output một phần).
- `result.final_state` (`str`): trạng thái cuối cùng (hoặc trạng thái tại thời điểm dừng lỗi).
- `result.trace` (`list[Step]`): danh sách các bước đã thực hiện, đánh số `step` từ `1`.
- `result.error` (`str | None`): `None` nếu thành công; nếu input sai, nêu ký hiệu và vị trí; nếu thiếu transition, nêu bước, trạng thái và ký hiệu input.

Nếu input có ký hiệu ngoài $\Sigma$, `result.output == ""`, `result.trace == []` và `result.final_state` vẫn là trạng thái bắt đầu: không có transition nào được thực hiện. Nếu thiếu transition, `output` và `trace` chứa phần đã chạy thành công.

## 3. Lưu ý khi đổ `trace` vào `MainWindow` (`src/gui/main_window.py`)

Trong `src/gui/main_window.py`, bảng `self.trace_table` đang đặt thứ tự 5 cột là:
`["Bước", "Trạng thái hiện tại", "Đầu vào", "Đầu ra", "Trạng thái kế tiếp"]`.

Trong khi đó, mỗi phần tử `s: Step` có 5 thuộc tính:
`s.step`, `s.current_state`, `s.input_symbol`, `s.next_state`, `s.output_symbol`.

Vì vậy khi điền từng dòng vào `self.trace_table`, TV5 cần map đúng cột:
- Cột 0 (`Bước`): `str(s.step)`
- Cột 1 (`Trạng thái hiện tại`): `s.current_state`
- Cột 2 (`Đầu vào`): `s.input_symbol`
- Cột 3 (`Đầu ra`): `s.output_symbol`
- Cột 4 (`Trạng thái kế tiếp`): `s.next_state`

Khi `not result.success`: vẫn hiển thị `result.trace` và `result.output` (output một phần) lên giao diện, đồng thời thông báo `result.error` và đánh dấu kết quả chưa hoàn tất (QU04).

## 4. Kiểm tra và đo thời gian

Từ thư mục gốc repo:

```powershell
python -m unittest tests.test_simulator -v
python tests/benchmark_time.py
```
