"""The CLI preferences `ce config` reads and writes."""

from __future__ import annotations

from ce.implementations.config.context import CLIConfig
from ce.implementations.utils.output import OUTPUT_FORMATS

SETTABLE_KEYS = {
    "output": "output_format",
}

KEY_HELP = {
    "output": f"Default output format. One of: {', '.join(OUTPUT_FORMATS)}",
}


def unknown_key_message(key: str) -> str:
    return f"Unknown key '{key}'. Valid keys: {', '.join(sorted(SETTABLE_KEYS))}."


def apply_assignments(
    cli_config: CLIConfig,
    assignments: tuple[str, ...],
) -> tuple[list[str], list[str]]:
    """Apply KEY=VALUE assignments to cli_config.

    Returns the lines describing what changed and the errors found. An
    assignment with an error is skipped; the others are still applied.
    """
    changed: list[str] = []
    errors: list[str] = []

    for assignment in assignments:
        if "=" not in assignment:
            errors.append(f"Invalid format '{assignment}' — expected KEY=VALUE.")
            continue

        key, _, value = assignment.partition("=")
        key = key.strip().lower()
        value = value.strip()

        if key not in SETTABLE_KEYS:
            errors.append(unknown_key_message(key))
            continue

        field = SETTABLE_KEYS[key]

        if key == "output" and value not in OUTPUT_FORMATS:
            errors.append(
                f"Invalid value '{value}' for 'output'. "
                f"Must be one of: {', '.join(OUTPUT_FORMATS)}."
            )
            continue

        setattr(cli_config, field, value)
        changed.append(f"{key} = {value}")

    return changed, errors


def reset_preferences(current: CLIConfig) -> CLIConfig:
    """Defaults for every preference, keeping environments and the active one."""
    return CLIConfig(
        current_environment=current.current_environment,
        environments=current.environments,
    )
