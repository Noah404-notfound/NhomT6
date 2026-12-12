"""Đo thời gian mô phỏng theo n (độ dài input) và m (số transition), mục 6.4.
Chạy từ thư mục gốc repo: python -m tests.benchmark_time  (hoặc python tests/benchmark_time.py)

Tự dùng Simulator của TV4 (src.simulator.simulate) nếu import được; nếu không thì dùng bản tham chiếu tạm và in cảnh báo.
"""
import gc
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # chạy được cả dạng python tests/benchmark_time.py

from src.data import Machine, SimulationResult, Step, Transition, load_machine

try:
    from src.simulator import simulate
    BAN_THAM_CHIEU = False
except ImportError:
    BAN_THAM_CHIEU = True

    def simulate(machine, text):
        """Bản tham chiếu tạm, chỉ để chạy thử script. KHÔNG dùng số đo của nó trong báo cáo."""
        state, out, trace = machine.start_state, [], []
        for i, a in enumerate(text, 1):
            t = machine.find(state, a)
            if t is None:
                return SimulationResult("".join(out), state, trace, False, f"thiếu transition ({state}, {a}) ở bước {i}")
            trace.append(Step(i, state, a, t.to_state, t.output_symbol))
            out.append(t.output_symbol)
            state = t.to_state
        return SimulationResult("".join(out), state, trace)


def do(machine, text, repeats=5):
    times = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        result = simulate(machine, text)
        times.append(time.perf_counter() - t0)
        assert result.success, result.error
    return sum(times) / repeats, min(times)


def full_machine(k):
    """Máy đầy đủ k trạng thái trên bảng chữ cái {a, b}: m = 2k transition."""
    states = [f"s{i}" for i in range(k)]
    m = Machine(states, ["a", "b"], ["0", "1"], "s0")
    for q in states:
        for a in "ab":
            m.add_transition(Transition(q, a, random.choice(states), random.choice("01")))
    return m


if __name__ == "__main__":
    random.seed(1)
    if BAN_THAM_CHIEU:
        print("CẢNH BÁO: chưa import được Simulator của nhóm, đang dùng bản tham chiếu tạm. Số liệu chỉ để thử script.\n")
    sample = load_machine(Path(__file__).resolve().parent.parent / "examples" / "mealy_sample.json")
    print(f"A. Theo n (máy mẫu, m = {len(sample.transitions)})")
    print("n, trung_binh_s, nho_nhat_s, micro_giay_tren_ky_hieu")
    for n in (10**3, 10**4, 10**5, 10**6):
        text = "".join(random.choice("01") for _ in range(n))
        avg, best = do(sample, text)
        print(f"{n}, {avg:.5f}, {best:.5f}, {avg / n * 1e6:.3f}")

    print("\nB. Theo m (n = 100000, máy đầy đủ k trạng thái x 2 ký hiệu)")
    print("m, trung_binh_s, nho_nhat_s")
    text = "".join(random.choice("ab") for _ in range(10**5))
    for k in (5, 50, 500, 5000):
        machine = full_machine(k)
        avg, best = do(machine, text)
        print(f"{len(machine.transitions)}, {avg:.5f}, {best:.5f}")

    print("\nC. Ảnh hưởng của bộ thu gom rác (n = 10^5 và 10^6, máy mẫu)")
    print("n, gc, micro_giay_tren_ky_hieu")
    for n in (10**5, 10**6):
        text = "".join(random.choice("01") for _ in range(n))
        for bat in (True, False):
            gc.collect()
            if not bat:
                gc.disable()
            avg, _ = do(sample, text)
            gc.enable()
            print(f"{n}, {'bat' if bat else 'tat'}, {avg / n * 1e6:.3f}")
