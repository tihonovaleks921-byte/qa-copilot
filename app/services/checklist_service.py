def generate_checklist(user_story: str) -> str:
    """Generate a Markdown QA checklist from a user story."""

    validate_user_story(user_story)
    checklist = build_markdown(user_story)

    return checklist


def validate_user_story(user_story: str) -> None:
    """Validate a user story."""
    if not user_story.strip():
        raise ValueError("User story must not be empty.")


def build_markdown(user_story: str) -> str:
    """Build a Markdown QA checklist from a user story."""
    checklist_data = build_checklist(user_story)
    functional_markdown = build_checks_markdown(checklist_data["functional_checks"])
    validation_markdown = build_checks_markdown(checklist_data["validation_checks"])
    negative_markdown = build_checks_markdown(checklist_data["negative_checks"])

    checklist = f"""
## User Story
{checklist_data["user_story"]}

## Functional checks
{functional_markdown}

## Validation checks

{validation_markdown}

## Negative checks

{negative_markdown}
"""
    return checklist.strip()


def build_checklist(user_story: str) -> dict:
    """Build a dictionary QA checklist from a user story."""
    checklist = {
        "user_story": user_story,
        "functional_checks": [
            "Verify the main happy-path scenario",
            "Verify the expected result for valid input",
        ],
        "validation_checks": [
            "Verify required fields",
            "Verify invalid input handling",
        ],
        "negative_checks": [
            "Verify behavior with incorrect data",
            "Verify behavior when required data is missing",
        ],
    }
    return checklist


def build_checks_markdown(checks: list[str]) -> str:
    """Build a Markdown QA checklist from a list."""
    markdown = ""

    for check in checks:
        markdown += f"- [ ] {check}\n"

    return markdown.rstrip()
