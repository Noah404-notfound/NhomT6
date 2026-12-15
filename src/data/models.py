"""Cấu trúc dữ liệu của chương trình Mealy Machine (mục 3.3 và 5.2 của báo cáo)."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Transition:
    """Một cung chuyển: (from_state, input_symbol) -> (to_state, output_symbol)."""
    from_state: str
    input_symbol: str
    to_state: str
    output_symbol: str


@dataclass(frozen=True)
class Step:
    """Một dòng của bảng vết (trace)."""
    step: int
    current_state: str
    input_symbol: str
    next_state: str
    output_symbol: str


@dataclass
class Machine:
    """Định nghĩa một Mealy Machine.

    transitions là hash map khóa (from_state, input_symbol) nên tra cứu O(1) trung bình.
    Cung khai báo lặp khóa không ghi đè cung đầu tiên mà được giữ trong duplicates,
    để Validator báo lỗi V4 thay vì mất dữ liệu.
    """
    states: list[str]
    input_alphabet: list[str]
    output_alphabet: list[str]
    start_state: str
    transitions: dict[tuple[str, str], Transition] = field(default_factory=dict)
    duplicates: list[Transition] = field(default_factory=list)

    def add_transition(self, t: Transition) -> bool:
        """Thêm một cung. Trả về False (và ghi vào duplicates) nếu khóa đã có."""
        key = (t.from_state, t.input_symbol)
        if key in self.transitions:
            self.duplicates.append(t)
            return False
        self.transitions[key] = t
        return True

    def find(self, state: str, symbol: str) -> Transition | None:
        """Tra cung theo (state, symbol); None nếu thiếu."""
        return self.transitions.get((state, symbol))


@dataclass
class SimulationResult:
    """Kết quả của một lần mô phỏng; khi dừng giữa chừng success=False và error nêu nguyên nhân."""
    output: str = ""
    final_state: str = ""
    trace: list[Step] = field(default_factory=list)
    success: bool = True
    error: str | None = None

