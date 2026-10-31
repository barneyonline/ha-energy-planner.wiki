<img src="images/banners/hub-and-input-setup.png" alt="Setup and Configuration — Your inputs, devices and planning preferences." width="1200">

Create a named planner, then use **Configure** to manage its inputs and policy. The page name is retained for existing links; the planner and tracked vehicles are sibling devices rather than a Planner Hub with planning-area subentries.

## Configuration sections

Initial setup asks for a planner name. Then open **Configure → Planner settings** to map inputs and manage six areas:

- Energy, battery, grid, and data.
- Climate and presence.
- Enphase.
- Safety and troubleshooting.
- EV charging.
- Planning and priorities.

For export-only operation, use the narrower [Export Limit requirements](Enphase-Export-Limit#setup-and-independent-control); unrelated energy inputs are optional.

For a safe initial rollout:

1. Map tariff forecasts, PV forecasts, household load, battery SOC, and only the devices you intend to manage.
2. Confirm Recorder retains the selected household-load sensor.
3. Review EV, battery, grid, climate, and confirmation limits.
4. Enable the individual climate, EV, or Enphase control switches you want to evaluate.
5. Leave **Automatic control** off while the load model learns and you review **Current state**, **Next actions**, and the **Plan** calendar.
6. Run the safety check and resolve missing, stale, or unconfirmed inputs.
7. Turn on **Automatic control** only when the plan and mapped device behavior are understood.

**Automatic control** records the operator's request for active control. **Armed** is the actual command-authority gate; unsafe or incomplete evidence keeps it off even when automatic-control intent is retained.

EV charging uses one **Charger control** switch (or an `input_boolean` helper) for both on and off commands. Separate start/stop controls and button commands are no longer supported. Reloading removes those old mappings while preserving the mapped charger switch and recovery evidence. If only separate controls were configured, select a stateful charger control in **Configure → Planner settings** before enabling EV control. Saved ownership remains pending when its original charger control is missing or cannot be confirmed off.

Saving mapped inputs may briefly make planner entities unavailable while their listeners are rebuilt. Concurrent updates from one settings save share that reload and preserve automatic recovery; after the required safety checks pass, Armed returns on. Policy-only changes apply without rebuilding the integration.

The service lists the planner device and tracked vehicles as siblings. Planner entities stay on the planner device; vehicle telemetry stays in its source integration. Existing vehicle subentries migrate on reload or when saving vehicle changes, preserving profile IDs, settings and calibration associations. See [Vehicle Profiles](EV-Vehicles).

## Recommended setup order

1. Create the entry with a unique **Planner name**.
2. Open **Configure → Planner settings → Energy, battery, grid, and data** and map forecasts, gross household consumption, and battery SOC. Confirm Recorder history and realistic battery/grid limits.
3. Add EV inputs, climate/presence, or Enphase as needed. Review each area's operating and feedback settings.
4. Set the horizon and priorities. The default horizon is **12 hours**, with **5-minute** slots; preserve a longer horizon only when forecasts support it.
5. Enable the relevant **Climate control**, **EV control**, **Enphase Profile control** or **Enphase Export Limit control** switches while leaving **Automatic control** off.
6. Review model readiness, **Current state**, **Next actions**, and the **Plan** calendar. Use `ha_energy_planner.replan` for an immediate refresh if needed.
7. Run `ha_energy_planner.run_preflight`, resolve blockers, and follow [Safety and Production](Safety-and-Production) before enabling Automatic control.

## Device and entity structure

Each named entry has a planner device with these surfaces, plus a device for each saved vehicle profile:

| Surface | Purpose |
| --- | --- |
| Automatic control | Retained operator request for active control. |
| Climate control / EV control / Enphase Profile control / Enphase Export Limit control | Select the areas to plan for and control. Turning an area off restores its owned state. |
| Armed | Effective command-authority gate. |
| Mode | Stable `review`, `recovery`, or `active` state. |
| Current state / Next actions | Combined device state, next decisions, and supporting attributes. Disabled control areas are omitted. |
| Plan calendar | Upcoming plan windows and retained confirmed activity, in the Home Assistant timezone; see [Plan Calendar](Plan-Calendar). |
| Recovery | Consumption sample acceptance, pending plan and startup validation progress; see [Recovery Diagnostics](Recovery-Diagnostics). |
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

Use **Configure → Planner settings** for mapping and policy changes, and Configure vehicle options for profiles. Use **Settings → System → Repairs** for a missing legacy vehicle target-SOC mapping.

Use one planner with [vehicle profiles](EV-Vehicles) for a shared charger. Separate chargers use separate entries with isolated history, arming and audit data; active chargers share household grid-capacity accounting. The same charger, thermostat, climate automation, or Enphase actuator cannot be controlled by multiple entries. Include `config_entry_id` in actions when multiple planners are loaded.

## Related pages

- [Energy Planning](Energy-Planning)
- [EV Charging](EV-Charging)
- [Climate and Presence](Climate-and-Presence)
- [Enphase and AI](Enphase-and-AI)
- [Safety and Production](Safety-and-Production)
