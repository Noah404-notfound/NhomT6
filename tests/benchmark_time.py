"""Đo thời gian mô phỏng theo độ dài input (mục 6.4 của báo cáo).

Chạy từ thư mục gốc repo:  python tests/benchmark_time.py
Nếu có Simulator của TV4 (src/simulator, hàm simulate(machine, text) trả SimulationResult)
thì đo Simulator thật; nếu chưa có thì đo bộ mô phỏng tham chiếu bên dưới và ghi rõ trong kết quả
(số liệu đó chưa phải của Simulator nhóm, không đưa vào báo cáo như số liệu cuối).
"""
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.data import SimulationResult, Step, load_machine  # noqa: E402

LENGTHS = (1_000, 10_000, 100_000, 1_000_000)
REPEATS = 5


def reference_simulate(machine, text):
    """Bộ mô phỏng tham chiếu: mỗi ký hiệu một lần tra find() là O(1) trung bình."""
    allowed = set(machine.input_alphabet)  # dựng một lần ngoài vòng lặp
    state, out, trace = machine.start_state, [], []
    for i, ch in enumerate(text, start=1):
        if ch not in allowed:
            return SimulationResult("".join(out), state, trace, False, f"Ký hiệu '{ch}' ngoài bảng chữ cái (vị trí {i}).")
        t = machine.find(state, ch)
        if t is None:
            return SimulationResult("".join(out), state, trace, False, f"Thiếu transition ({state}, {ch}) (vị trí {i}).")
        trace.append(Step(i, state, ch, t.to_state, t.output_symbol))
        state = t.to_state
        out.append(t.output_symbol)
    return SimulationResult("".join(out), state, trace)


def pick_simulator():
    try:
        from src.simulator import simulate  # type: ignore
        return simulate, "Simulator của TV4 (src.simulator)"
    except ImportError:
        return reference_simulate, "bộ mô phỏng THAM CHIẾU (chưa có src.simulator)"


def main():
    simulate, label = pick_simulator()
    machine = load_machine(ROOT / "examples" / "mealy_sample.json")
    print(f"Python {sys.version.split()[0]} | đo bằng: {label}")
    print(f"{'độ dài input':>14} | {'trung vị (ms)':>14} | {'ms / 1000 ký hiệu':>18}")
    for n in LENGTHS:
        text = ("01" * n)[:n]
        times = []
        for _ in range(REPEATS):
            start = time.perf_counter()
            result = simulate(machine, text)
            times.append((time.perf_counter() - start) * 1000)
        assert result.success, result.error
        med = statistics.median(times)
        print(f"{n:>14,} | {med:>14.2f} | {med / n * 1000:>18.4f}")


if __name__ == "__main__":
    main()
