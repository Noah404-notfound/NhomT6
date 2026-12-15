"""Formal validation for deterministic Mealy machines (V1-V6, QU01)."""
from __future__ import annotations

from dataclasses import dataclass

from src.data.models import Machine


@dataclass(frozen=True)
class ValidationIssue:
    """One validation error or completeness warning."""

    code: str
    message: str


@dataclass(frozen=True)
class ValidationReport:
    """Validation outcome; completeness issues are warnings under QU01."""

    errors: tuple[ValidationIssue, ...] = ()
    warnings: tuple[ValidationIssue, ...] = ()

    @property
    def is_valid(self) -> bool:
        return not self.errors

    @property
    def messages(self) -> tuple[str, ...]:
        return tuple(issue.message for issue in (*self.errors, *self.warnings))


# Public catalogue used by the GUI and documentation to list supported checks.
SUPPORTED_RULES = {
    "V1": "Q không rỗng và không có tên trạng thái trùng nhau.",
    "V2": "Σ không rỗng và không có ký hiệu đầu vào trùng nhau.",
    "V3": "Γ không rỗng và không có ký hiệu đầu ra trùng nhau.",
    "V4": "Trạng thái ban đầu thuộc Q.",
    "V5": "Mọi chuyển trạng thái chỉ dùng trạng thái và ký hiệu đã khai báo.",
    "V6": "Mỗi cặp (trạng thái, đầu vào) có tối đa một chuyển trạng thái.",
    "QU01": "Cặp (trạng thái, đầu vào) thiếu chuyển trạng thái được báo cảnh báo.",
}


class Validator:
    """Check a Machine against the group's Mealy-machine rules."""

    @staticmethod
    def validate(machine: Machine) -> ValidationReport:
        errors: list[ValidationIssue] = []
        warnings: list[ValidationIssue] = []

        Validator._check_unique_nonempty(machine.states, "Q", "trạng thái", errors)
        Validator._check_unique_nonempty(
            machine.input_alphabet, "Σ", "ký hiệu đầu vào", errors
        )
        Validator._check_unique_nonempty(
            machine.output_alphabet, "Γ", "ký hiệu đầu ra", errors
        )

        states = set(machine.states)
        inputs = set(machine.input_alphabet)
        outputs = set(machine.output_alphabet)

        if machine.start_state not in states:
            errors.append(ValidationIssue(
                "V4", f"V4: Trạng thái ban đầu '{machine.start_state}' không thuộc Q."
            ))

        seen_pairs: set[tuple[str, str]] = set()
        all_transitions = [*machine.transitions.values(), *machine.duplicates]
        for transition in all_transitions:
            if transition.from_state not in states:
                errors.append(ValidationIssue(
                    "V5", f"V5: Trạng thái nguồn '{transition.from_state}' không thuộc Q."
                ))
            if transition.to_state not in states:
                errors.append(ValidationIssue(
                    "V5", f"V5: Trạng thái đích '{transition.to_state}' không thuộc Q."
                ))
            if transition.input_symbol not in inputs:
                errors.append(ValidationIssue(
                    "V5", f"V5: Ký hiệu đầu vào '{transition.input_symbol}' không thuộc Σ."
                ))
            if transition.output_symbol not in outputs:
                errors.append(ValidationIssue(
                    "V5", f"V5: Ký hiệu đầu ra '{transition.output_symbol}' không thuộc Γ."
                ))

            key = (transition.from_state, transition.input_symbol)
            if key in seen_pairs:
                errors.append(ValidationIssue(
                    "V6",
                    "V6: Chuyển trạng thái bị khai báo trùng cho "
                    f"(trạng thái='{transition.from_state}', đầu vào='{transition.input_symbol}').",
                ))
            seen_pairs.add(key)

        if machine.states and machine.input_alphabet:
            missing = [
                (state, symbol)
                for state in machine.states
                for symbol in machine.input_alphabet
                if (state, symbol) not in seen_pairs
            ]
            if missing:
                rendered = ", ".join(f"({state}, {symbol})" for state, symbol in missing)
                warnings.append(ValidationIssue(
                    "QU01", f"QU01: Thiếu chuyển trạng thái cho: {rendered}."
                ))

        return ValidationReport(tuple(errors), tuple(warnings))

    @staticmethod
    def _check_unique_nonempty(
        values: list[str], set_name: str, item_name: str, rule_code: str,
        errors: list[ValidationIssue],
    ) -> None:
        if not values:
            errors.append(ValidationIssue(
                f"V{ {'Q': 1, 'Σ': 2, 'Γ': 3}[set_name] }",
                f"V{ {'Q': 1, 'Σ': 2, 'Γ': 3}[set_name] }: {set_name} không được để trống.",
            ))
            return
        seen: set[str] = set()
        duplicates: list[str] = []
        duplicate_values: set[str] = set()
        for value in values:
            if value in seen and value not in duplicate_values:
                duplicates.append(value)
                duplicate_values.add(value)
            seen.add(value)
        if duplicates:
            rendered = ", ".join(repr(value) for value in duplicates)
            errors.append(ValidationIssue(
                f"V{rule}",
                f"V{rule}: Trùng {item_name} trong {set_name}: {rendered}.",
            ))

