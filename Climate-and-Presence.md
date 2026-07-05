<img src="images/banners/climate-and-presence.svg" alt="Climate and Presence banner" width="100%">

Use this page to configure climate planning, weather context, presence detection, comfort targets, HVAC power estimation, automations, and manual override behavior.

## Contents

- [Setup](#setup)
- [Climate inputs](#climate-inputs)
- [Presence inputs](#presence-inputs)
- [Climate plan entities](#climate-plan-entities)
- [Weather forecast](#weather-forecast)
- [Manual override and automations](#manual-override-and-automations)
- [Thermal model](#thermal-model)
- [Related pages](#related-pages)

## Setup

1. Add **Presence** and select one or more person entities.
2. Add **Climate** and select the climate entity.
3. Select occupied low and high temperature helpers.
4. Optionally select weather, HVAC power, automation, scheduler, and manual override helpers.
5. Press **Replan**.

Presence is deliberately a separate device so occupancy state can be reviewed independently from climate control.

## Climate inputs

| Field | Expected input | Notes |
| --- | --- | --- |
| Daikin Climate | Climate entity | The planner can control it only after active mode is enabled, dry-run is off, preflight passes, and production is armed. |
| Daikin Power Sensor | Optional power sensor | Used for thermal-model learning. |
| Weather Forecast | Weather entity | For Bureau of Meteorology, choose the **Hourly** weather entity. |
| Climate Automations | Automation entities | Planner can pause these during planner-owned HVAC actions. |
| Scheduler Change Helper | Optional input boolean | Marks scheduler-owned climate changes. |
| Manual Override Helper | Optional input boolean | Exposes manual override state. |
| Occupied Low Temperature | Input number | Lower occupied comfort bound. |
| Occupied High Temperature | Input number | Upper occupied comfort bound. |

## Presence inputs

The Presence device accepts multiple `person` entities.

Planning behavior:

- Any person home means occupied.
- All configured people away means away.
- Missing or unknown presence can degrade climate planning and block certain HVAC actions.

## Climate plan entities

The Climate device exposes:

- **Climate plan**
- **Climate current state**
- **Climate next state**

The plan attributes include:

- 24-hour timeline
- current state
- next planned state
- estimated energy in kWh
- planned HVAC actions
- issues that affect climate planning

## Weather forecast

Weather forecast is optional but useful for thermal planning.

Choose a weather entity with near-term forecast points. For Bureau of Meteorology, use the **Hourly** weather entity because Energy Planner uses near-term temperature forecast points.

## Manual override and automations

Energy Planner is conservative around manual control:

- Manual climate changes create a temporary override.
- Planner-owned HVAC changes have a guard window so they are not misclassified as manual changes.
- Mapped automations can be paused during planner-owned control and restored later.
- `ha_energy_planner.set_manual_hvac_override` can block planner HVAC control for a bounded duration.

Example:

```yaml
service: ha_energy_planner.set_manual_hvac_override
data:
  duration_minutes: 120
  reason: manual_evening_adjustment
```

## Thermal model

When HVAC power and indoor temperature data are available, Energy Planner stores compact thermal-model evidence. The model helps estimate flexible HVAC load for preconditioning or suppression decisions.

The model ignores non-finite values and tolerates older persisted data formats.

## Related pages

- [Hub and Input Setup](Hub-and-Input-Setup)
- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
