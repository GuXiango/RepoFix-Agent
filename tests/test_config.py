import pytest
from pydantic import ValidationError

from repofix.config import Settings


def test_max_steps() -> None:
    settings = Settings(max_steps=50)

    assert settings.max_steps == 50


def test_invalid_max_steps() -> None:
    with pytest.raises(ValidationError):
        Settings(max_steps=-1)
