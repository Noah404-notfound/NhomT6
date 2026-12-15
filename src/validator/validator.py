"""Formal validation for deterministic Mealy machines (V1-V5, V6/QU01)."""
from __future__ import annotations

from dataclasses import dataclass

from src.data.models import Machine


@dataclass(frozen=True)
class ValidationIssue:
    """Một lỗi hoặc cảnh báo: mã luật (V1–V5, QU01) và thông báo tiếng Việt nêu nguyên nhân, vị trí."""

    code: str
    message: str


@dataclass(frozen=True)
class ValidationReport:
    """Kết quả kiểm tra một máy: danh sách lỗi (chặn mô phỏng) và cảnh báo (không chặn)."""

    errors: tuple[ValidationIssue, ...] = ()
    warnings: tuple[ValidationIssue, ...] = ()

    @property
    def is_valid(self):
        """True khi không có lỗi; cảnh báo QU01 không làm máy mất hợp lệ."""
        return not self.errors

    @property
    def messages(self):
        """Thông báo của mọi lỗi rồi đến mọi cảnh báo."""
        return tuple(issue.message for issue in (*self.errors, *self.warnings))


SUPPORTED_RULES = {
    "V1": "Q không rỗng và không có tên trạng thái trùng nhau.",
    "V2": "Σ, Γ không rỗng, không có ký hiệu trùng và ký hiệu transition phải thuộc alphabet tương ứng.",
    "V3": "Trạng thái ban đầu thuộc Q.",
    "V4": "Mỗi cặp (trạng thái, đầu vào) có tối đa một chuyển trạng thái.",
    "V5": "Trạng thái nguồn và trạng thái đích của transition phải thuộc Q.",
    "V6": "Thiếu chuyển trạng thái được ghi nhận bằng cảnh báo QU01.",
    "QU01": "Cặp (trạng thái, đầu vào) thiếu chuyển trạng thái được báo cảnh báo.",
}


class Validator:
    """Kiểm tra tính hợp lệ của máy Mealy theo các luật V1–V6; không phụ thuộc giao diện."""

    @staticmethod
    def validate(machine: Machine) -> ValidationReport:
        """Áp dụng V1–V5 (lỗi) và V6/QU01 (cảnh báo thiếu cung); không bao giờ ném ngoại lệ."""
        errors = []
        warnings = []

        states_list = machine.states
        inputs_list = machine.input_alphabet
        outputs_list = machine.output_alphabet

        Validator._check_unique_nonempty(
            states_list, "V1", "Q", errors
        )
        Validator._check_unique_nonempty(
            inputs_list, "V2", "Σ", errors
        )
        Validator._check_unique_nonempty(
            outputs_list, "V2", "Γ", errors
        )

        states = set(states_list)
        inputs = set(inputs_list)
        outputs = set(outputs_list)

        if machine.start_state not in states:
            errors.append(ValidationIssue(
                "V3",
                f"V3: Trạng thái bắt đầu '{machine.start_state}' không thuộc Q."
            ))

        seen_pairs = set()
        all_transitions = [
            *machine.transitions.values(),
            *machine.duplicates,
        ]

        for transition in all_transitions:
            if transition.from_state not in states:
                errors.append(ValidationIssue(
                    "V5",
                    f"V5: Trạng thái nguồn '{transition.from_state}' không thuộc Q."
                ))

            if transition.to_state not in states:
                errors.append(ValidationIssue(
                    "V5",
                    f"V5: Trạng thái đích '{transition.to_state}' không thuộc Q."
                ))

            if transition.input_symbol not in inputs:
                errors.append(ValidationIssue(
                    "V2",
                    f"V2: Ký hiệu đầu vào '{transition.input_symbol}' không thuộc Σ."
                ))

            if transition.output_symbol not in outputs:
                errors.append(ValidationIssue(
                    "V2",
                    f"V2: Ký hiệu đầu ra '{transition.output_symbol}' không thuộc Γ."
                ))

            key = (transition.from_state, transition.input_symbol)
            if key in seen_pairs:
                errors.append(ValidationIssue(
                    "V4",
                    f"V4: Có nhiều transition cho cặp "
                    f"({transition.from_state}, {transition.input_symbol})."
                ))
            else:
                seen_pairs.add(key)

        if states and inputs:
            missing = [
                (state, symbol)
                for state in machine.states
                for symbol in machine.input_alphabet
                if (state, symbol) not in seen_pairs
            ]

            if missing:
                details = ", ".join(
                    f"({state}, {symbol})" for state, symbol in missing
                )
                warnings.append(ValidationIssue(
                    "QU01",
                    f"V6 (QU01): Thiếu chuyển trạng thái cho các cặp: {details}."
                ))

        return ValidationReport(
            errors=tuple(errors),
            warnings=tuple(warnings),
        )

    @staticmethod
    def _check_unique_nonempty(items, code, label, errors):
        """Báo lỗi khi tập `items` rỗng hoặc có phần tử trùng (nêu rõ phần tử trùng)."""
        if not items:
            errors.append(ValidationIssue(
                code, f"{code}: {label} không được rỗng."
            ))

        if len(items) != len(set(items)):
            repeated = ", ".join(f"'{x}'" for x in dict.fromkeys(i for i in items if items.count(i) > 1))
            errors.append(ValidationIssue(
                code, f"{code}: {label} không được có phần tử trùng: {repeated}."
            ))
