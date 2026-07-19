from app.models.checklist import Checklist

def generate_checklist(user_story: str) -> str:
    """Generate a Markdown QA checklist from a user story."""

    validate_user_story(user_story)
    checklist = build_checklist(user_story)

    return build_markdown(checklist)


def validate_user_story(user_story: str) -> None:
    """Validate a user story."""
    if not user_story.strip():
        raise ValueError("User story must not be empty.")


def build_markdown(checklist: Checklist) -> str:
    """Build a Markdown QA checklist from a user story."""
    functional_markdown = build_checks_markdown(checklist.functional_checks)
    validation_markdown = build_checks_markdown(checklist.validation_checks)
    negative_markdown = build_checks_markdown(checklist.negative_checks)

    markdown  = f"""
## User Story
{checklist.user_story}

## Functional checks
{functional_markdown}

## Validation checks
{validation_markdown}

## Negative checks
{negative_markdown}
    """
    return markdown.strip()


def build_checklist(user_story: str) -> Checklist:
    """Build QA checklist data from a user story."""
    return Checklist(
        user_story=user_story,
        functional_checks=[
            "Verify the main happy-path scenario",
            "Verify the expected result for valid input",
        ],
        validation_checks=[
            "Verify required fields",
            "Verify invalid input handling",
        ],
        negative_checks=[
            "Verify behavior with incorrect data",
            "Verify behavior when required data is missing",
        ],
    )


def build_checks_markdown(checks: list[str]) -> str:
    """Format a list of checks as Markdown checkboxes."""
    markdown = ""

    for check in checks:
        markdown += f"- [ ] {check}\n"

    return markdown.rstrip()
