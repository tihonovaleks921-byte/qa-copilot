import pytest

from app.services.checklist_service import (
    generate_checklist,
    validate_user_story,
    build_markdown,
)


def test_generate_checklist() -> None:
    user_story = "As a user, I want to log in"
    result = generate_checklist(user_story)
    print(result)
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
    result = build_markdown(user_story)

    assert user_story in result
    assert "- [ ]" in result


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
