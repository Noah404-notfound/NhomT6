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
    "V1": "Q is non-empty and contains no duplicate state names.",
    "V2": (
        "Σ and Γ are non-empty and contain no duplicate symbols; "
        "transition symbols belong to their declared alphabets."
    ),
    "V3": "The start state belongs to Q.",
    "V4": "A state/input pair has at most one transition.",
    "V5": "Every transition source and target belongs to Q.",
    "V6": "Missing state/input pairs are reported as warnings under QU01.",
}


class Validator:
    """Check a Machine against the group's Mealy-machine rules."""

    @staticmethod
    def validate(machine: Machine) -> ValidationReport:
        errors: list[ValidationIssue] = []
        warnings: list[ValidationIssue] = []

        Validator._check_unique_nonempty(
            machine.states, "Q", "state", "V1", errors
        )
        Validator._check_unique_nonempty(
            machine.input_alphabet, "Σ", "input symbol", "V2", errors
        )
        Validator._check_unique_nonempty(
            machine.output_alphabet, "Γ", "output symbol", "V2", errors
        )

        states = set(machine.states)
        inputs = set(machine.input_alphabet)
        outputs = set(machine.output_alphabet)

        if machine.start_state not in states:
            errors.append(ValidationIssue(
                "V3", f"V3: Start state '{machine.start_state}' is not in Q."
            ))

        seen_pairs: set[tuple[str, str]] = set()
        all_transitions = [*machine.transitions.values(), *machine.duplicates]
        for transition in all_transitions:
            if transition.from_state not in states:
                errors.append(ValidationIssue(
                    "V5", f"V5: Transition source '{transition.from_state}' is not in Q."
                ))
            if transition.to_state not in states:
                errors.append(ValidationIssue(
                    "V5", f"V5: Transition target '{transition.to_state}' is not in Q."
                ))
            if transition.input_symbol not in inputs:
                errors.append(ValidationIssue(
                    "V2", f"V2: Input symbol '{transition.input_symbol}' is not in Σ."
                ))
            if transition.output_symbol not in outputs:
                errors.append(ValidationIssue(
                    "V2", f"V2: Output symbol '{transition.output_symbol}' is not in Γ."
                ))

            key = (transition.from_state, transition.input_symbol)
            if key in seen_pairs:
                errors.append(ValidationIssue(
                    "V4",
                    "V4: Duplicate transition for "
                    f"(state='{transition.from_state}', input='{transition.input_symbol}').",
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
                    "V6", f"V6 (QU01): Missing transitions for: {rendered}."
                ))

        return ValidationReport(tuple(errors), tuple(warnings))

    @staticmethod
    def _check_unique_nonempty(
        values: list[str], set_name: str, item_name: str, rule_code: str,
        errors: list[ValidationIssue],
    ) -> None:
        if not values:
            errors.append(ValidationIssue(
                rule_code,
                f"{rule_code}: {set_name} must not be empty.",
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
                rule_code,
                f"{rule_code}: Duplicate {item_name}(s) in {set_name}: {rendered}.",
            ))

