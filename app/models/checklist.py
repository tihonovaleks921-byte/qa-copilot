from dataclasses import dataclass


@dataclass
class Checklist:
    user_story: str
    functional_checks: list[str]
    validation_checks: list[str]
    negative_checks: list[str]