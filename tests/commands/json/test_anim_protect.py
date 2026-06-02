"""Tests regarding animal protection commands."""

from __future__ import annotations

import pytest

from deebot_client.commands.json import GetAnimProtect, SetAnimProtect
from deebot_client.events import AnimProtectEvent
from tests.helpers import get_request_json, get_success_body

from . import assert_command, assert_set_command


@pytest.mark.parametrize(
    ("enabled", "start", "end"),
    [
        (True, "19:00", "08:00"),
        (False, "21:30", "06:15"),
        (True, "00:00", "23:59"),
    ],
)
async def test_GetAnimProtect(*, enabled: bool, start: str, end: str) -> None:
    """Testing get animal protection."""
    json, firmware_event = get_request_json(
        get_success_body({"enable": 1 if enabled else 0, "start": start, "end": end})
    )
    await assert_command(
        GetAnimProtect(),
        json,
        (firmware_event, AnimProtectEvent(enabled=enabled, start=start, end=end)),
    )


@pytest.mark.parametrize(
    ("enabled", "start", "end"),
    [
        (True, "19:00", "08:00"),
        (False, "21:30", "06:15"),
    ],
)
async def test_SetAnimProtect(*, enabled: bool, start: str, end: str) -> None:
    """Testing set animal protection."""
    args = {"enable": 1 if enabled else 0, "start": start, "end": end}
    await assert_set_command(
        SetAnimProtect(enable=enabled, start=start, end=end),
        args,
        AnimProtectEvent(enabled=enabled, start=start, end=end),
    )
