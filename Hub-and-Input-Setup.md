<img src="images/banners/hub-and-input-setup.svg" alt="Setup and Configuration banner" width="100%">

Create a named planner, then use **Configure** to manage its inputs and policy. The page name is retained for existing links; current versions use one device per entry rather than a Planner Hub with planning-area subentries.

## Configuration sections

| Section | Inputs and settings |
| --- | --- |
| **Energy, battery, grid, and data** | Import/export tariffs, primary and optional second PV forecast, measured household load, battery SOC, optional carbon and observed PV power; battery capacity/efficiency/power limits, grid limits, freshness, outage grace, and confidence thresholds. |
| **Climate and presence** | Main thermostat, comfort helpers, people, optional HVAC power/weather, zones, automations, scheduler guard pair, manual override; preconditioning and cycle policy. |
| **Enphase** | Profile entity, scenario profile names, minimum hold time, and minimum savings. |
| **Safety and troubleshooting** | Optional AI Task provider, AI timeout, notifications, command cooldowns, daily action caps, and default-off Bypass safety gates. |
| **EV charging** | SOC, charging state, vehicle target SOC, optional connection state, charger controls, ready-by time, charge rate, continuous/opportunistic/daylight policy, keep-on, and confirmation settings. |
| **Planning and priorities** | Planning horizon, interval, and six distinct ordered objectives: cost, comfort, EV readiness, battery reserve, solar self-consumption, and carbon. |

Configure only the device areas you intend to use. Leave optional entity fields empty when no suitable source exists. Runtime control switches live on the device, separately from Configure.

<img src="images/configuration-overview.png" alt="Energy Planner Configure dialog with its six settings sections collapsed" width="588">

*The six sections share one Configure dialog and Submit button.*

## Recommended setup order

1. Create the entry with a unique **Planner name**.
2. Open **Configure → Energy, battery, grid, and data** and map forecasts, gross household consumption, and battery SOC. Confirm Recorder history and realistic battery/grid limits.
3. Add EV inputs, climate/presence, or Enphase as needed. Review each area's operating and feedback settings.
4. Set the horizon and priorities. The default horizon is **12 hours**, with **5-minute** slots; preserve a longer horizon only when forecasts support it.
5. Enable the relevant **Climate control**, **EV control**, and **Enphase control** switches while leaving **Automatic control** off.
6. Review model readiness, **Current state**, **Next actions**, and the **Plan** calendar. Use `ha_energy_planner.replan` for an immediate refresh if needed.
7. Run `ha_energy_planner.run_preflight`, resolve blockers, and follow [Safety and Production](Safety-and-Production) before enabling Automatic control.

## Device and entity structure

Each named entry has one Energy Planner device with these surfaces:

| Surface | Purpose |
| --- | --- |
| Automatic control | Retained operator request for active control. |
| Climate control / EV control / Enphase control | Select the areas to plan for and control. Turning an area off restores its owned state. |
| Armed | Effective command-authority gate. |
| Mode | Stable `review`, `recovery`, or `active` state. |
| Current state / Next actions | Combined device state, next decisions, and supporting attributes. Disabled control areas are omitted. |
| Plan calendar | Read-only upcoming actions and complete EV charging windows, in the Home Assistant timezone. |
| Decision summary / Plan health | Accepted and rejected decision evidence; `healthy`, `degraded`, or `unsafe` plan health. |
| Current load forecast / Load forecast coverage score | Expected household load in kW and latest evaluated model coverage with active-model details. |
| Planning duration | Refresh duration in milliseconds and phase evidence. |
| Explain / Restore safe state | On-demand AI explanation and restoration. |

**Advanced: Replan now**, **Advanced: Run safety check**, **Advanced: Arm safety gate**, **Advanced: Disarm safety gate**, and **Advanced: Resume control** are disabled by default in the entity registry. Enable an advanced button if you want it visible, or use its corresponding Home Assistant action.

Entity IDs depend on the entry name and registry history. Select your actual entities rather than copying IDs from the older wiki. Diagnostic attributes and generated summaries are support evidence, not a stable automation API.

### Plan calendar example

<img src="images/plan-calendar.png" alt="Home Assistant Plan calendar in list view showing a Climate: Release climate control event" width="560">

*This example shows a climate release action in calendar list view. Your events depend on enabled control areas and the current plan. EV charging windows appear when charging slots are allocated.*

## Input selection rules

- Household load must be measured gross consumption in W/kW/MW, with Recorder history. An energy total, forecast, PV generation sensor, or signed net-grid sensor is unsuitable.
- For Solcast, use **Forecast Today** and optionally **Forecast Tomorrow** as the separate second PV input. **Peak Forecast Today** does not provide the required detailed series.
- EV planning requires **EV SOC sensor**, **EV charging state entity**, and **Vehicle target SOC entity**. Use a live percentage target; there is no fallback target-SOC option.
- For Bureau of Meteorology climate forecasts, select the **Hourly** weather entity.
- Configure both **Scheduler Change Helper** and **Climate Scheduler Guard Timer**, or leave both empty.
- AI accepts an `ai_task` entity. Leave it empty if explanations are not required.

## Reconfiguration and multiple EVs

Use **Configure** for normal mapping and policy changes. The entry menu's **Reconfigure** flow specifically repairs a missing vehicle target-SOC mapping in older configurations.

Create one named planner per EV. Each has isolated entities, history, arming, and audit data; active EVs share household grid-capacity accounting. The same charger, thermostat, climate automation, or Enphase actuator cannot be controlled by multiple entries. Include `config_entry_id` in actions when multiple planners are loaded.

## Related pages

- [Energy Planning](Energy-Planning)
- [EV Charging](EV-Charging)
- [Climate and Presence](Climate-and-Presence)
- [Enphase and AI](Enphase-and-AI)
- [Safety and Production](Safety-and-Production)
