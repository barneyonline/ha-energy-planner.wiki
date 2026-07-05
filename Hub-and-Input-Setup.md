<img src="images/banners/hub-and-input-setup.svg" alt="Hub and Input Setup banner" width="100%">

Use this page to understand the Planner Hub, planning-area subentries, entity selection, reconfiguration, and the device/entity structure created by Energy Planner.

## Contents

- [Planner Hub](#planner-hub)
- [Planning-area entries](#planning-area-entries)
- [Device and entity structure](#device-and-entity-structure)
- [Reconfigure inputs](#reconfigure-inputs)
- [Entity selection rules](#entity-selection-rules)
- [Recommended setup order](#recommended-setup-order)
- [Related pages](#related-pages)

## Planner Hub

The first setup flow creates the Planner Hub. It does not require any inputs.

The hub exposes system controls and diagnostics, including:

- **Enabled** switch
- **Dry run** switch
- **AI enabled** switch
- **Replan** button
- **Run preflight** button
- **Restore safe state** button
- **Arm production control** and **Disarm production control** buttons
- **Pause control** and **Resume control** buttons
- Plan status, confidence breakdown, dry-run comparison, production readiness, control block reason, execution audit, support bundle summary

## Planning-area entries

Inputs are added after the hub is created. Use the buttons at the top of the Energy Planner integration page.

| Area | Required when used | Optional inputs |
| --- | --- | --- |
| Energy | Import price, export price, PV forecast, baseline load forecast, battery SOC | HAEO is configured through the default `haeo.optimize` service when available. |
| Climate | Climate entity, comfort low/high helpers | HVAC power sensor, weather, automations, scheduler helper, manual override helper. |
| Presence | One or more person entities | None. |
| Enphase | System profile select entity | Restore, consume battery, and charge battery profile names. |
| AI | AI Task entity | AI enable switch controls whether advice is requested. |
| EV | EV SOC | Charging state, connected state, target SOC helper, ready-by helper, start and stop controls. |

## Device and entity structure

Energy Planner follows a hub-style Home Assistant layout:

```mermaid
flowchart TD
    A["Energy Planner hub"] --> B["System device"]
    A --> C["Energy device"]
    A --> D["Climate device"]
    A --> E["Presence device"]
    A --> F["Enphase device"]
    A --> G["AI device"]
    A --> H["EV device"]
    B --> I["Safety controls and diagnostics"]
    C --> J["Cost, confidence, tariffs, forecasts"]
    D --> K["Climate current state, next state, 24-hour plan"]
    E --> L["Occupancy state"]
    F --> M["Profile current state, next state, 24-hour plan"]
    G --> N["Advice status and rejection reason"]
    H --> O["Charging plan, current charge state, next charge state"]
```

Each planning area is its own Home Assistant device with relevant entities underneath it. This keeps the integration page readable and makes it easier to add selected entities to dashboards.

## Reconfigure inputs

Use the gear or overflow menu on the planning-area device to reconfigure mapped inputs.

Reconfigure flows are available for:

- Energy
- Climate
- Presence
- Enphase
- AI
- EV

Successful reconfiguration shows **Reconfigure Successful**.

## Entity selection rules

Energy Planner validates entity domains and units before accepting inputs.

Examples:

- Battery SOC must be a percentage sensor or compatible percentage state.
- EV target SOC can be a number/input number/select/input select helper, or a read-only battery percentage sensor.
- EV ready-by can be a time/input datetime/input text/select/input select entity.
- EV start/stop controls can be switch, button, input boolean, or input button entities.
- PV forecast can be power or energy forecast data.
- Weather should be a weather entity when using climate planning.

For Solcast PV Forecast, choose **Forecast Today**, not **Peak Forecast Today**. Energy Planner needs the detailed forecast points, not only the peak value. If you need a full rolling 24-hour Solcast horizon, create a combined Today/Tomorrow template sensor.

For Bureau of Meteorology, choose the **Hourly** weather entity for climate planning.

## Recommended setup order

1. Add the Planner Hub.
2. Add Energy inputs.
3. Add Presence inputs.
4. Add Climate inputs.
5. Add Enphase inputs.
6. Add EV inputs.
7. Add AI only after the deterministic plan surfaces are behaving as expected.
8. Turn **Enabled** on and keep **Dry run** on.
9. Press **Replan**.
10. Review dry-run comparison, confidence breakdown, 24-hour plans, and preflight.

## Related pages

- [Installation](Installation)
- [Energy Planning](Energy-Planning)
- [EV Charging](EV-Charging)
- [Climate and Presence](Climate-and-Presence)
- [Enphase and AI](Enphase-and-AI)
- [Safety and Production](Safety-and-Production)
