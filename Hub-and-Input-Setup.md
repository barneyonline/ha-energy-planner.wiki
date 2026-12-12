<img src="images/banners/hub-and-input-setup.png" alt="Setup and Configuration — Your inputs, devices and planning preferences." width="1200">

## Configuration sections

Choose a **Planner name**, then open **Configure → Planner settings**.

| Section | What to set |
| --- | --- |
| Energy, grid and battery | Tariffs, PV forecast sources, household load, battery and grid limits. |
| Climate and presence | Main thermostat, zones, comfort, occupancy and preconditioning. |
| Enphase | Profile mappings and independent [Export Limit control](Enphase-Export-Limit). |
| AI and notifications | [Decision source and AI Task providers](Enphase-and-AI#ai-setup), plus fallback alerts. |
| Charger and charging policy | Charger feedback, control, power, pricing and scheduling. |

Other options appear directly under **Configure**.

- **Dedicated vehicle** sets SOC, target, ready-by and vehicle power for one car. For a shared charger, use **Add vehicle** for each car, then **Edit vehicle** or **Remove vehicle**.
- **Climate rooms and airflow** appears after you map zones. Set up room sensors, pairs and verified safe open sets here.
- **Advanced settings** covers priorities, equipment overrides and action limits. Some timing, cost and confidence fields appear only if previously customised.

<details>
<summary>Configure menu with tracked vehicles</summary>

<img src="images/configuration-overview.jpg" alt="Configure menu with tracked vehicles" width="580">

</details>

<details>
<summary>Five sections in Planner settings</summary>

<img src="images/planner-settings.jpg" alt="Five sections in Planner settings" width="580">

</details>

**Automatic control** records the operator's request for active control. **Armed** is the actual command-authority gate; unsafe or incomplete evidence keeps it off even when automatic-control intent is retained.

EV charging uses one **EV charger control** switch (or an `input_boolean` helper) for both on and off commands. Separate start/stop controls and button commands are no longer supported. Reloading removes those old mappings while preserving the mapped charger switch and recovery evidence. If only separate controls were configured, select a stateful charger control in **Configure → Planner settings** before enabling EV control. Saved ownership remains pending when its original charger control is missing or cannot be confirmed off.

Saving mapped inputs may briefly make planner entities unavailable while their listeners are rebuilt. Concurrent updates from one settings save share that reload and preserve automatic recovery; after the required safety checks pass, Armed returns on. Policy-only changes apply without rebuilding the integration.

The service lists the planner device and tracked vehicles as siblings. Planner entities stay on the planner device; vehicle telemetry stays in its source integration. Existing vehicle subentries migrate on reload or when saving vehicle changes, preserving profile IDs, settings and calibration associations. See [Vehicle Profiles](EV-Vehicles).

## Recommended setup order

1. Create the entry with a unique **Planner name**.
2. Open **Configure → Planner settings → Energy, grid and battery** and map forecasts, gross household consumption, and battery SOC. Confirm Recorder history and realistic battery/grid limits.
3. Add EV inputs, climate/presence, or Enphase as needed. Review each area's operating and feedback settings.
4. Review **Advanced settings → Planning and priorities**. The default horizon is **12 hours**, with **5-minute** slots; preserve a longer horizon only when forecasts support it.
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
| Mode | Review, Recovering or Active, including partial and forced states. |
| Current state / Next actions | Combined device state, next decisions, and supporting attributes. Disabled control areas are omitted. |
| Plan calendar | Upcoming plan windows and retained confirmed activity, in the Home Assistant timezone; see [Plan Calendar](Plan-Calendar). |
| Recovery | Consumption sample acceptance, pending plan and startup validation progress; see [Recovery Diagnostics](Recovery-Diagnostics). |
| Decision summary / Plan health | Accepted and rejected decision evidence; `healthy`, `degraded`, or `unsafe` plan health. |
| Current load forecast / Load forecast coverage score | Expected household load in kW and latest evaluated model coverage with active-model details. |
| Planning duration | Refresh duration in milliseconds and phase evidence. |
| [Force Active](Safety-and-Production#force-active) | Request immediate activation with temporary exceptions. |
| Explain / Restore safe state | On-demand AI explanation and restoration. |

**Advanced: Replan now**, **Advanced: Run safety check**, **Advanced: Arm safety gate**, **Advanced: Disarm safety gate**, and **Advanced: Resume control** are disabled by default in the entity registry. Enable an advanced button if you want it visible, or use its corresponding Home Assistant action.

Entity IDs depend on the entry name and registry history. Select your actual entities rather than copying IDs from the older wiki. Diagnostic attributes and generated summaries are support evidence, not a stable automation API.

### Plan calendar example

<img src="images/plan-calendar.jpg" alt="Home Assistant Plan calendar in list view showing a Climate: Release climate control event" width="560">

*The list shows planned Export Limit, pre-cooling and climate release actions. A planned event does not confirm that a device acted. Your events depend on enabled control areas and the current plan. EV charging windows appear when charging slots are allocated.*

## Input selection rules

- Household load must be measured gross consumption in W/kW/MW, with Recorder history. An energy total, forecast, PV generation sensor, or signed net-grid sensor is unsuitable.
- For Solcast, use **Forecast Today** and optionally **Forecast Tomorrow** under **PV forecast sources**. **Peak Forecast Today** does not provide the required detailed series.
- EV planning requires **Vehicle SOC sensor**, **EV charging state entity**, and **Vehicle target SOC sensor**. Use a live percentage target; there is no fallback target-SOC option.
- For Bureau of Meteorology climate forecasts, select the **Hourly** weather entity.
- Configure both **Scheduler Change Helper** and **Climate Scheduler Guard Timer**, or leave both empty.
- **Explain** and scheduled AI planning can share an AI Task provider or use separate providers.

## Reconfiguration and multiple EVs

Use **Configure → Planner settings** for mapping and policy changes, and Configure vehicle options for profiles. Use **Settings → System → Repairs** for a missing legacy vehicle target-SOC mapping.

Use one planner with [vehicle profiles](EV-Vehicles) for a shared charger. Separate chargers use separate entries with isolated history, arming and audit data; active chargers share household grid-capacity accounting. The same charger, thermostat, climate automation, or Enphase actuator cannot be controlled by multiple entries. Include `config_entry_id` in actions when multiple planners are loaded.

## Related pages

- [Energy Planning](Energy-Planning)
- [EV Charging](EV-Charging)
- [Climate and Presence](Climate-and-Presence)
- [Enphase and AI](Enphase-and-AI)
- [Safety and Production](Safety-and-Production)
