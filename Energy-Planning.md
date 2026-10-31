<img src="images/banners/energy-planning.png" alt="Energy Planning — Tariffs, solar, load forecasts and battery reserves." width="1200">

Use **Configure → Energy, battery, grid, and data** to map forecasts, measured household demand, battery SOC, and safety limits. Current versions use a built-in deterministic planner and Recorder-trained load model. HAEO and HAFO support was removed in 0.9.3.

## Input fields

| Field | Expected input | Guidance |
| --- | --- | --- |
| Amber import price sensor | Current and forecast price sensor in $/kWh, AUD/kWh, c/kWh, or compatible units | Needs timestamped forecast coverage; a current price alone is insufficient for a safe full-horizon plan. |
| Amber export price sensor | Current and forecast feed-in price sensor | Used to value export and the opportunity cost of consuming solar locally. |
| PV forecast sensor | External power or energy forecast | For Solcast choose **Forecast Today**, not **Peak Forecast Today**. |
| Second PV forecast sensor | Optional continuation forecast | For Solcast choose **Forecast Tomorrow**, distinct from the primary sensor, with timezone-aware timestamps. Leave empty if the primary already covers the horizon. |
| Household load sensor | Measured gross whole-home consumption in W, kW, or MW | Required for built-in training; Recorder must retain its history. |
| Battery SOC sensor | Percentage sensor | Used with configured battery reserve, capacity, efficiency, and power limits. |
| Grid carbon intensity forecast sensor | Optional gCO₂/kWh or kgCO₂/kWh sensor | Enables carbon-aware ranking; leave empty if unavailable. |
| Observed PV power sensor | Optional measured PV power in W/kW/MW | Supports forecast validation and calibration. Must differ from the forecast sensor. |

Solar forecasts still come from another integration. The built-in load model does not replace the external PV forecast.

<details>
<summary>Example: tariff, solar, and household-load mappings</summary>

<img src="images/energy-inputs.png" alt="Energy input settings mapping Amber Express import and export prices, Solcast Forecast Today and Tomorrow, and measured household consumption" width="588">

*This installation uses Amber Express, Solcast, and a measured consumption sensor from Enphase Cloud. Select equivalent entities from your own integrations; additional fields continue below the captured area.*

</details>

## Built-in household-load forecast

Energy Planner trains locally from up to **28 days** of Home Assistant Recorder history. Select a gross consumption sensor, not signed net grid flow, a cumulative kWh total, PV generation, or an external load forecast. The model excludes known EV charging and measured HVAC demand where possible so planned flexible loads are not counted twice.

Readiness requires at least **three qualifying local days**, adequate production-bucket observations, leakage-free holdout validation against persistence, and at least **90% conservative-bound coverage**. Qualifying days need at least **80% valid cleaned 15-minute buckets**. Three calendar days alone do not guarantee readiness: recurring gaps or poor validation can keep the model in learning.

The model accounts for weekday/weekend patterns and daylight-saving changes. Expected load supports cost estimates; conservative load bounds protect grid-import limits. Training runs in the background and publishes only for the current source/configuration.

Review these diagnostic entities:

- **Current load forecast**: expected demand in kW with model and forecast evidence.
- **Load forecast coverage score**: the latest evaluated training coverage; attributes distinguish the latest attempt from a retained active model.
- **Plan health** and **Next actions**: source problems, coverage, and corrective steps.

Models aged **24–72 hours** are visibly degraded with reduced load confidence. Learning, stale, and failed models block forecast-dependent control under normal safety settings. Fix the source or history problem and allow training to complete; the default-off safety bypass is not a substitute for a usable model.

## Brief household-load outages

The default grace is **360 minutes (six hours)**, configurable from zero (disabled) to **1440 minutes (24 hours)**. Earlier positive settings below six hours are raised once on upgrade; subsequent explicit choices are preserved. A quality-approved model and conservative capacity checks are required. Numeric samples with stale or invalid source clocks follow the bounded fallback path.

See [EV charging during consumption outages](EV-Load-Recovery) for the 1 kW margin, starts and continuation, manual Charge now, sample acceptance and recovery deadlines. The [Recovery sensor](Recovery-Diagnostics) explains why a visible numeric sample has not yet restored authority.

## Forecast horizon and data quality

The default planning horizon is **12 hours** at **5-minute** intervals. Configure both in **Planning and priorities**. Existing longer horizons are retained on upgrade; verify that the actual forecast series supports them.

Continuous usable coverage is classified as:

| Coverage | Classification |
| --- | --- |
| At least 12 hours | Healthy coverage |
| 8 to under 12 hours | Degraded coverage |
| Under 8 hours | Unsafe coverage |

Internal gaps, stale timestamps, unavailable values, and invalid numerics remain safety problems. Required point-only inputs no longer count as complete forecasts, and the planner does not silently repeat the final point through a missing horizon. Today/Tomorrow PV stitching uses the second input directly; a combined template sensor is no longer necessary for that purpose.

Data-quality evidence identifies the weakest source, affected entities, available coverage, and suggested correction. Numeric confidence thresholds remain configurable by source and control area. Optional carbon or weather confidence does not cap unrelated device actions; climate still checks its own weather, tariff, and load confidence.

Default freshness windows are **30 minutes for prices** and **120 minutes for forecasts**. Adjust only to match the source's actual update behavior and inspect coverage as well as age.

## Battery, grid, and priorities

Set your actual minimum battery SOC, usable capacity, round-trip efficiency, charge/discharge power, and grid import/export limits. Defaults are estimates, not detected hardware ratings.

The planner compares marginal value across solar self-consumption, export, battery storage, EV charging, and climate shifts. Conservative PV lower bounds and load upper bounds constrain flexible demand. The six priority objectives are configurable, but their order cannot override hard constraints.

Enphase actuation selects verified profiles; it does not directly set battery charge/discharge power. Multiple EV entries reserve household capacity together and retain uncertain reservations until a stop or restoration is confirmed.

## Cost and plan evidence

**Decision summary** attributes expose `estimated_cost` and `estimated_cost_horizon_hours`. The estimate uses expected household load, PV, tariffs, battery context, and projected EV/HVAC demand, with Home Assistant's currency and the actual priced horizon. It is a planning estimate rather than a billing total.

Use **Next actions** and **Plan** calendar events to inspect timing, desired state, constraints, priority, and energy-budget evidence. The older Estimated daily cost, Confidence breakdown, and per-area plan sensors are retired.

## Source integrations

Typical sources include the Home Assistant Amber Electric integration or Amber Express for tariffs, Solcast for PV forecasts, and a meter or energy integration exposing gross household power and battery SOC. Bureau of Meteorology's **Hourly** weather entity can supply climate context. Select by the actual entity data and units, even when using a different provider.

## Solar calibration and background training

Solcast detailed forecast interval values represent average kW even if the daily parent sensor declares kWh. PV calibration restarts from corrected evidence; legacy models and snapshots are discarded. Explicit W/kW/MW forecast units remain supported. Recorder training publishes only for the current configuration; failed EV history imports back off for 15 minutes. Forecast-dependent commands still require healthy inputs and a usable model.

## Related pages

- [Setup and Configuration](Hub-and-Input-Setup)
- [EV Charging](EV-Charging)
- [Climate and Presence](Climate-and-Presence)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
