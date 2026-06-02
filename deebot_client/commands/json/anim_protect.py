"""Animal protection time window commands.

Sets and reads the GOAT mowers' pet/animal protection time window
(no mowing inside the start/end window when enabled).

App payload (captured from the official ECOVACS app):

    setAnimProtect: {"enable": 0|1, "start": "HH:MM", "end": "HH:MM"}
    getAnimProtect (data): same shape
"""

from __future__ import annotations

from types import MappingProxyType
from typing import TYPE_CHECKING, Any

from deebot_client.command import InitParam
from deebot_client.events import AnimProtectEvent
from deebot_client.message import HandlingResult

from .common import JsonGetCommand, JsonSetCommand

if TYPE_CHECKING:
    from deebot_client.event_bus import EventBus


_ENABLE = "enable"
_START = "start"
_END = "end"


class GetAnimProtect(JsonGetCommand):
    """Get animal protection command."""

    NAME = "getAnimProtect"

    @classmethod
    def _handle_body_data_dict(
        cls, event_bus: EventBus, data: dict[str, Any]
    ) -> HandlingResult:
        """Handle message->body->data and notify the correct event subscribers."""
        event_bus.notify(
            AnimProtectEvent(
                enabled=bool(data[_ENABLE]),
                start=str(data[_START]),
                end=str(data[_END]),
            )
        )
        return HandlingResult.success()


class SetAnimProtect(JsonSetCommand):
    """Set animal protection command."""

    NAME = "setAnimProtect"
    get_command = GetAnimProtect
    _mqtt_params = MappingProxyType(
        {
            _ENABLE: InitParam(bool),
            _START: InitParam(str),
            _END: InitParam(str),
        }
    )

    def __init__(self, enable: bool, start: str, end: str) -> None:
        super().__init__(
            {
                _ENABLE: 1 if enable else 0,
                _START: start,
                _END: end,
            }
        )
