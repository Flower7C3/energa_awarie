"""Calendar entity for planned Energa shutdowns (built-in mode)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from homeassistant.components.calendar import CalendarEntity, CalendarEvent
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import dt as dt_util

from .const import (
    CONF_AREA,
    CONF_CITY,
    CONF_COUNTY,
    CONF_STREET,
    COUNTY_OPTIONS,
    DOMAIN,
)
from .coordinator import EnergaOutagesCoordinator
from .entity import EnergaAwarieEntity


def _upcoming_planned(planned: list[dict[str, Any]]) -> list[dict[str, Any]]:
    now = datetime.now(timezone.utc)
    upcoming = [o for o in planned if o["end_date"] > now]
    return sorted(upcoming, key=lambda x: x["start_date"])


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: EnergaOutagesCoordinator = hass.data[DOMAIN][entry.entry_id][
        "coordinator"
    ]
    county_id = entry.data[CONF_COUNTY]
    county_name = COUNTY_OPTIONS.get(county_id, str(county_id))
    async_add_entities(
        [
            EnergaPlannedOutageCalendar(
                coordinator,
                entry.entry_id,
                county_id,
                county_name,
                entry.data.get(CONF_AREA, ""),
                entry.data.get(CONF_CITY, ""),
                entry.data.get(CONF_STREET, ""),
            )
        ]
    )


class EnergaPlannedOutageCalendar(EnergaAwarieEntity, CalendarEntity):
    """Planowane wyłączenia w kalendarzu integracji."""

    _attr_has_entity_name = True
    _attr_translation_key = "planned_calendar"
    _attr_icon = "mdi:calendar-clock"

    def __init__(
        self,
        coordinator: EnergaOutagesCoordinator,
        entry_id: str,
        county_id: int,
        county_name: str,
        area: str,
        city: str,
        street: str,
    ) -> None:
        super().__init__(
            coordinator, entry_id, county_id, county_name, area, city, street
        )
        self._attr_unique_id = f"{entry_id}_planned_calendar"

    def _outages(self) -> list[dict[str, Any]]:
        if not self.coordinator.data:
            return []
        planned = self.coordinator.data.get("planned", [])
        return _upcoming_planned(planned)

    def _event_from_outage(self, outage: dict[str, Any]) -> CalendarEvent:
        guid = outage.get("guid") or (
            f"{outage['start_date'].isoformat()}_{outage['end_date'].isoformat()}"
        )
        summary = f"Energa planowane — {self._location_label}"
        description = outage.get("description", "")
        start = dt_util.as_local(outage["start_date"])
        end = dt_util.as_local(outage["end_date"])
        if end <= start:
            end = start + timedelta(minutes=1)
        return CalendarEvent(
            uid=f"{self._entry_id}_{guid}",
            summary=summary.strip(),
            description=description,
            start=start,
            end=end,
        )

    async def async_get_events(
        self, hass: HomeAssistant, start_date: datetime, end_date: datetime
    ) -> list[CalendarEvent]:
        events: list[CalendarEvent] = []
        for outage in self._outages():
            ev = self._event_from_outage(outage)
            if ev.end <= start_date or ev.start >= end_date:
                continue
            events.append(ev)
        events.sort(key=lambda e: e.start)
        return events

    @property
    def event(self) -> CalendarEvent | None:
        outages = self._outages()
        if not outages:
            return None
        return self._event_from_outage(outages[0])