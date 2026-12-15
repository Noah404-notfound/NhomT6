"""Chạy bộ test trong tests/test_cases.json qua Data, Validator và Simulator.

Dùng (từ thư mục gốc):  python tests/run_tests.py truoc_sua
Mỗi lần chạy tạo một file CSV mới trong tests/results/, không ghi đè lần trước.
"""
import csv
import json
import platform
import subprocess
import sys
from datetime import datetime
from uuid import uuid4
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.data import MachineFileError, load_machine, machine_from_dict
from src.simulator import simulate
from src.validator import Validator


def run_case(case):
    """Trả về (đạt?, kết quả thực tế)."""
    exp = case["expected"]
    source = case["machine"]
    try:
        if isinstance(source, str):
            machine = load_machine(ROOT / "examples" / source)
        else:
            machine = machine_from_dict(source)
    except MachineFileError as e:
        return exp.get("load_error", "\0") in str(e), {"load_error": str(e)}
    if "load_error" in exp:
        return False, {"load_error": None}

    if "errors" in exp:
        report = Validator.validate(machine)
        actual = {
            "errors": sorted({i.code for i in report.errors}),
            "warnings": sorted({i.code for i in report.warnings}),
        }
        return actual == {k: sorted(exp[k]) for k in actual}, actual

    r = simulate(machine, case["input"])
    actual = {
        "success": r.success,
        "output": r.output,
        "final_state": r.final_state,
        "steps": len(r.trace),
    }
    ok = all(actual[k] == exp[k] for k in actual)
    if "trace" in exp:
        actual["trace"] = [
            f"{s.current_state},{s.input_symbol},{s.next_state},{s.output_symbol}" for s in r.trace
        ]
        ok = ok and actual["trace"] == exp["trace"]
        ok = ok and [s.step for s in r.trace] == list(range(1, len(r.trace) + 1))
    if "error_contains" in exp:
        actual["error"] = r.error
        ok = ok and exp["error_contains"] in (r.error or "")
    return ok, actual


def main():
    label = sys.argv[1] if len(sys.argv) > 1 else "lan_chay"
    cases = json.loads((ROOT / "tests" / "test_cases.json").read_text(encoding="utf-8"))["cases"]
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                                capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = "?"
    commit = commit or "không có thông tin git"
    env = f"{platform.system()} {platform.release()}, Python {platform.python_version()}, commit {commit}"

    rows, groups = [], {}
    print(env)
    print(f"{'Mã':<9}{'Nhóm':<11}{'Kết quả':<10}Mô tả")
    for c in cases:
        try:
            ok, actual = run_case(c)
        except Exception as e:  # chương trình bị crash cũng tính là không đạt
            ok, actual = False, {"exception": repr(e)}
        status = "ĐẠT" if ok else "KHÔNG ĐẠT"
        print(f"{c['id']:<9}{c['group']:<11}{status:<10}{c['desc']}")
        if not ok:
            print(f"    mong đợi: {c['expected']}\n    thực tế : {actual}")
        g = groups.setdefault(c["group"], [0, 0])
        g[0] += ok
        g[1] += 1
        rows.append([c["id"], c["group"], c["desc"], json.dumps(c.get("input"), ensure_ascii=False),
                     json.dumps(c["expected"], ensure_ascii=False),
                     json.dumps(actual, ensure_ascii=False), status])

    passed = sum(g[0] for g in groups.values())
    print()
    for name, (p, n) in groups.items():
        print(f"{name:<11}{p}/{n}")
    print(f"Tỷ lệ đạt: {passed}/{len(cases)} = {passed / len(cases) * 100:.1f}%")

    out = ROOT / "tests" / "results"
    out.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    path = out / f"{stamp}_{label}_{uuid4().hex[:8]}.csv"
    with path.open("x", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Môi trường", env])
        w.writerow(["Tỷ lệ đạt", f"{passed}/{len(cases)}"])
        w.writerow(["Mã", "Nhóm", "Mô tả", "Input", "Mong đợi", "Thực tế", "Kết quả"])
        w.writerows(rows)
    print(f"Đã lưu: {path}")
    return passed == len(cases)


if __name__ == "__main__":
    # tránh lỗi font tiếng Việt trên terminal Windows
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(0 if main() else 1)
