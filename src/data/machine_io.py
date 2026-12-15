"""Đọc và ghi file JSON của Machine (mục 5.2 của báo cáo).

Phạm vi: chỉ kiểm tra ĐỊNH DẠNG file (đủ trường, đúng kiểu). Việc kiểm tra ngữ nghĩa
(V1-V6: ký hiệu thuộc bảng chữ cái, q0 thuộc Q, trùng cung...) thuộc về Validator.
"""
from __future__ import annotations

import json
from pathlib import Path

from .models import Machine, Transition

# Bản dịch thông báo lỗi của thư viện json (mặc định là tiếng Anh).
JSON_ERRORS = {
    "Expecting value": "thiếu giá trị hoặc giá trị không hợp lệ",
    "Expecting property name enclosed in double quotes": "tên trường phải đặt trong dấu nháy kép (hoặc thừa dấu phẩy)",
    "Expecting ',' delimiter": "thiếu dấu ','",
    "Expecting ':' delimiter": "thiếu dấu ':'",
    "Extra data": "thừa dữ liệu",
    "Unterminated string starting at": "chuỗi thiếu dấu nháy kép đóng",
    "Invalid control character at": "có ký tự điều khiển không hợp lệ trong chuỗi",
    "Invalid \\escape": "ký tự thoát '\\' không hợp lệ",
    "Invalid \\uXXXX escape": "mã thoát \\uXXXX không hợp lệ",
    "Illegal trailing comma before end of object": "thừa dấu phẩy trước '}'",
    "Illegal trailing comma before end of array": "thừa dấu phẩy trước ']'",
}


def _os_error_reason(e: Exception) -> str:
    """Nguyên nhân lỗi đọc/ghi file bằng tiếng Việt."""
    if isinstance(e, UnicodeDecodeError):
        return "file không phải văn bản UTF-8"
    if isinstance(e, PermissionError):
        return "không có quyền truy cập (hoặc file đang bị khóa)"
    if isinstance(e, FileNotFoundError):
        return "đường dẫn không tồn tại"
    if isinstance(e, IsADirectoryError):
        return "đường dẫn là một thư mục"
    return f"lỗi hệ thống (mã {getattr(e, 'errno', None)})"


LIST_FIELDS = ("states", "input_alphabet", "output_alphabet")
TRANSITION_FIELDS = ("from", "input", "to", "output")


class MachineFileError(Exception):
    """File không đọc được hoặc sai định dạng. str(lỗi) là thông báo tiếng Việt nêu nguyên nhân và vị trí."""


def _string_list(data: dict, name: str) -> list[str]:
    """Lấy trường `name` từ `data`, bắt buộc là danh sách chuỗi; sai thì ném MachineFileError nêu tên trường."""
    if name not in data:
        raise MachineFileError(f"Thiếu trường bắt buộc '{name}'.")
    value = data[name]
    if not isinstance(value, list):
        raise MachineFileError(f"Trường '{name}' phải là danh sách chuỗi.")
    for i, item in enumerate(value):
        if not isinstance(item, str):
            raise MachineFileError(f"Trường '{name}' phần tử thứ {i + 1} phải là chuỗi.")
    return list(value)


def machine_from_dict(data: object) -> Machine:
    """Dựng Machine từ dữ liệu JSON đã parse; ném MachineFileError nếu sai định dạng."""
    if not isinstance(data, dict):
        raise MachineFileError("Nội dung file phải là một đối tượng JSON {...}.")
    lists = {name: _string_list(data, name) for name in LIST_FIELDS}
    if "start_state" not in data:
        raise MachineFileError("Thiếu trường bắt buộc 'start_state'.")
    if not isinstance(data["start_state"], str):
        raise MachineFileError("Trường 'start_state' phải là chuỗi.")
    if "transitions" not in data:
        raise MachineFileError("Thiếu trường bắt buộc 'transitions'.")
    if not isinstance(data["transitions"], list):
        raise MachineFileError("Trường 'transitions' phải là danh sách các cung.")

    machine = Machine(start_state=data["start_state"], **lists)
    for i, item in enumerate(data["transitions"], start=1):
        where = f"Trường 'transitions', cung thứ {i}"
        if not isinstance(item, dict):
            raise MachineFileError(f"{where}: phải là đối tượng có bốn trường from, input, to, output.")
        for name in TRANSITION_FIELDS:
            if name not in item:
                raise MachineFileError(f"{where}: thiếu trường '{name}'.")
            if not isinstance(item[name], str):
                raise MachineFileError(f"{where}: trường '{name}' phải là chuỗi.")
        machine.add_transition(Transition(item["from"], item["input"], item["to"], item["output"]))
    return machine


def machine_to_dict(machine: Machine) -> dict:
    """Chuyển Machine thành dict theo đúng định dạng file (năm trường)."""
    all_transitions = list(machine.transitions.values()) + machine.duplicates
    return {
        "states": list(machine.states),
        "input_alphabet": list(machine.input_alphabet),
        "output_alphabet": list(machine.output_alphabet),
        "start_state": machine.start_state,
        "transitions": [
            {"from": t.from_state, "input": t.input_symbol, "to": t.to_state, "output": t.output_symbol}
            for t in all_transitions
        ],
    }


def load_machine(path: str | Path) -> Machine:
    """Đọc máy từ file JSON. Mọi lỗi đều được đổi thành MachineFileError, không để lọt exception khác."""
    path = Path(path)
    if not path.is_file():
        raise MachineFileError(f"Không tìm thấy file: {path}")
    try:
        # utf-8-sig: vẫn đọc được file có BOM (Notepad trên Windows thường thêm BOM khi lưu UTF-8)
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as e:
        raise MachineFileError(f"Không đọc được file {path}: {_os_error_reason(e)}") from e
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        reason = JSON_ERRORS.get(e.msg, "sai cú pháp")
        raise MachineFileError(f"File không phải JSON hợp lệ (dòng {e.lineno}, cột {e.colno}): {reason}") from e
    except RecursionError as e:  # JSON lồng quá sâu làm bộ phân tích vượt giới hạn đệ quy
        raise MachineFileError("File JSON lồng quá sâu, không thể phân tích.") from e
    return machine_from_dict(data)


def save_machine(machine: Machine, path: str | Path) -> None:
    """Ghi máy ra file JSON (UTF-8, thụt lề 2 khoảng trắng)."""
    path = Path(path)
    try:
        path.write_text(json.dumps(machine_to_dict(machine), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except OSError as e:
        raise MachineFileError(f"Không ghi được file {path}: {_os_error_reason(e)}") from e
