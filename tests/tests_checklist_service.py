import pytest

from app.models.checklist import Checklist
from app.services.checklist_service import (
    generate_checklist,
    validate_user_story,
    build_markdown,
    build_checklist,
)


def test_generate_checklist() -> None:
    user_story = "As a user, I want to log in"
    result = generate_checklist(user_story)
    assert isinstance(result, str)
    assert result
    assert "- [ ]" in result
    assert user_story in result


@pytest.mark.parametrize("user_story", ["", "  ", "\n\t"])
def test_generate_checklist_rejects_empty_user_story(user_story: str) -> None:
    with pytest.raises(
        ValueError,
        match="User story must not be empty",
    ):
        generate_checklist(user_story)


def test_generate_checklist_returns_same_result_for_same_input() -> None:
    user_story = "As a user, I want to log in"
    first_result = generate_checklist(user_story)
    second_result = generate_checklist(user_story)

    assert first_result == second_result


def test_build_markdown_includes_user_story() -> None:
    user_story = "As a user, I want to log in"
    checklist_data = build_checklist(user_story)
    result = build_markdown(checklist_data)

    assert user_story in result
    assert "- [ ]" in result
    assert "## Functional checks" in result
    assert "## Validation checks" in result
    assert "## Negative checks" in result


@pytest.mark.parametrize("user_story", ["", "  ", "\n\t"])
def test_validate_user_story_rejects_empty_input(user_story: str) -> None:
    with pytest.raises(
        ValueError,
        match="User story must not be empty",
    ):
        validate_user_story(user_story)


def test_validate_user_story_accepts_valid_input() -> None:
    user_story = "As a user, I want to log in"
    validate_user_story(user_story)


def test_build_checklist_data() -> None:
    checklist = Checklist(
        user_story="As a user, I want to log in",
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

    assert checklist.user_story == "As a user, I want to log in"
    assert checklist.functional_checks == [
        "Verify the main happy-path scenario",
        "Verify the expected result for valid input",
    ]
    assert checklist.validation_checks == [
            "Verify required fields",
            "Verify invalid input handling",
        ]
    assert checklist.negative_checks == [
            "Verify behavior with incorrect data",
            "Verify behavior when required data is missing",
        ]
