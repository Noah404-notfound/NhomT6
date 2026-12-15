"""Đối chiếu máy Mealy JFLAP (.jff) với JSON và Simulator của dự án.

Chạy từ thư mục gốc:
    python tests/compare_jflap.py

Script đọc độc lập XML JFLAP (read/transout), kiểm tra cấu trúc máy và
chạy cùng input trước khi đối chiếu với ``src.simulator.simulate``.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data import load_machine
from src.simulator import simulate


@dataclass(frozen=True)
class JflapMachine:
    states: frozenset[str]
    start_state: str
    transitions: dict[tuple[str, str], tuple[str, str]]


@dataclass(frozen=True)
class Case:
    code: str
    jff: str
    json: str
    input_file: str


CASES = (
    Case("SIM-M1", "mealy_sample.jff", "mealy_sample.json", "input_may_mau.txt"),
    Case("SIM-U5", "mealy_ung_dung.jff", "mealy_ung_dung.json", "input_ung_dung.txt"),
    Case("SIM-T2", "mealy_thieu.jff", "mealy_thieu.json", "input_thieu_transition.txt"),
)


def load_jflap(path: Path) -> JflapMachine:
    root = ET.parse(path).getroot()
    if root.findtext("type") != "mealy":
        raise ValueError(f"{path.name} không phải máy Mealy JFLAP.")

    automaton = root.find("automaton")
    if automaton is None:
        raise ValueError(f"{path.name} thiếu automaton.")

    states = {state.attrib["name"] for state in automaton.findall("state")}
    initial = [state.attrib["name"] for state in automaton.findall("state") if state.find("initial") is not None]
    if len(initial) != 1:
        raise ValueError(f"{path.name} phải có đúng một trạng thái bắt đầu.")

    id_to_name = {state.attrib["id"]: state.attrib["name"] for state in automaton.findall("state")}
    transitions: dict[tuple[str, str], tuple[str, str]] = {}
    for transition in automaton.findall("transition"):
        source = id_to_name[transition.findtext("from", "")]
        target = id_to_name[transition.findtext("to", "")]
        symbol = transition.findtext("read", "")
        output = transition.findtext("transout", "")
        key = (source, symbol)
        if key in transitions:
            raise ValueError(f"{path.name} có transition trùng {key!r}.")
        transitions[key] = (target, output)
    return JflapMachine(frozenset(states), initial[0], transitions)


def simulate_jflap(machine: JflapMachine, symbols: str) -> tuple[str, str, bool, int | None]:
    state = machine.start_state
    outputs: list[str] = []
    for position, symbol in enumerate(symbols, start=1):
        transition = machine.transitions.get((state, symbol))
        if transition is None:
            return "".join(outputs), state, False, position
        state, output = transition
        outputs.append(output)
    return "".join(outputs), state, True, None


def compare_case(case: Case) -> str:
    jflap = load_jflap(ROOT / "jflap" / case.jff)
    program_machine = load_machine(ROOT / "examples" / case.json)
    expected_transitions = {
        key: (transition.to_state, transition.output_symbol)
        for key, transition in program_machine.transitions.items()
    }
    assert jflap.states == frozenset(program_machine.states), f"{case.code}: tập trạng thái khác nhau"
    assert jflap.start_state == program_machine.start_state, f"{case.code}: trạng thái đầu khác nhau"
    assert jflap.transitions == expected_transitions, f"{case.code}: transition JFLAP khác JSON"

    symbols = (ROOT / "jflap" / case.input_file).read_text(encoding="utf-8").strip()
    j_output, j_state, j_success, j_error_step = simulate_jflap(jflap, symbols)
    result = simulate(program_machine, symbols)
    assert (j_output, j_state, j_success) == (result.output, result.final_state, result.success), (
        f"{case.code}: JFLAP và Simulator khác kết quả"
    )
    if not j_success:
        assert result.error is not None and f"bước {j_error_step}" in result.error

    jflap_result = j_output if j_success else f"dừng bước {j_error_step}; output={j_output}"
    program_result = result.output if result.success else f"dừng; output={result.output}"
    return f"{case.code}: input={symbols!r}; JFLAP={jflap_result}; Simulator={program_result}; KHỚP"


if __name__ == "__main__":
    for item in CASES:
        print(compare_case(item))
