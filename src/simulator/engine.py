"""Simulation Engine cho Mealy Machine (mục 4.3, 4.4 và 5.4 của báo cáo)."""
from __future__ import annotations

from collections.abc import Iterable

from ..data.models import Machine, SimulationResult, Step


def simulate(machine: Machine, input_symbols: Iterable[str]) -> SimulationResult:
    """Mô phỏng một máy Mealy đã qua Validator.

    Truyền chuỗi nếu mỗi ký hiệu là một ký tự. Với token nhiều ký tự,
    truyền danh sách ký hiệu đã tách để mỗi token được xử lý trong một bước.

    Hàm kiểm tra toàn bộ input thuộc ``machine.input_alphabet`` trước khi
    chạy. Vì vậy input sai không tạo output hay trace một phần. Nếu thiếu
    transition hợp lệ, kết quả vẫn giữ output và trace của các bước đã chạy.
    """
    # Materialize once so generators are supported and all input is
    # validated before any transition is executed (U8). QU04 is handled
    # below: a missing transition preserves completed output and trace.
    symbols = tuple(input_symbols)
    allowed_symbols = set(machine.input_alphabet)
    for position, symbol in enumerate(symbols, start=1):
        if symbol not in allowed_symbols:
            return SimulationResult(
                output="",
                final_state=machine.start_state,
                trace=[],
                success=False,
                error=(
                    f"Ký hiệu đầu vào {symbol!r} không thuộc bảng chữ cái "
                    f"(vị trí {position})."
                ),
            )

    current_state = machine.start_state
    output_symbols: list[str] = []
    trace: list[Step] = []

    for step_number, symbol in enumerate(symbols, start=1):
        transition = machine.find(current_state, symbol)
        if transition is None:
            return SimulationResult(
                output="".join(output_symbols),
                final_state=current_state,
                trace=trace,
                success=False,
                error=(
                    f"Thiếu chuyển trạng thái ở bước {step_number}, "
                    f"trạng thái {current_state!r}, ký hiệu đầu vào {symbol!r}."
                ),
            )

        trace.append(
            Step(
                step=step_number,
                current_state=current_state,
                input_symbol=symbol,
                next_state=transition.to_state,
                output_symbol=transition.output_symbol,
            )
        )
        output_symbols.append(transition.output_symbol)
        current_state = transition.to_state

    return SimulationResult(
        output="".join(output_symbols),
        final_state=current_state,
        trace=trace,
        success=True,
        error=None,
    )
