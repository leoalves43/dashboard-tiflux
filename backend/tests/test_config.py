"""Settings come from the environment; some names are taken by the hosting platform."""

import pytest

from app.config import Settings

REQUIRED = {"token_tiflux": "t", "db_user": "u", "db_password": "p", "db_name": "n"}


def test_platform_tz_does_not_change_calendar_timezone(monkeypatch: pytest.MonkeyPatch) -> None:
    # Vercel reserves TZ and runs functions in UTC.
    monkeypatch.setenv("TZ", ":UTC")
    monkeypatch.delenv("APP_TIMEZONE", raising=False)
    assert Settings(_env_file=None, **REQUIRED).tz == "America/Sao_Paulo"


def test_app_timezone_overrides_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_TIMEZONE", "America/Manaus")
    assert Settings(_env_file=None, **REQUIRED).tz == "America/Manaus"
