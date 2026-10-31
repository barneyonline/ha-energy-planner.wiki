<img src="images/banners/ev-charging.png" alt="EV Charging — The right charge, at the right time." width="1200">

Energy Planner schedules and controls charging directly through Home Assistant. A separate EV Smart Charging integration is no longer required. Use **Configure → Planner settings → EV charging** for shared charger mappings and policy. Use Configure vehicle options for tracked profiles.

## Required inputs and controls

| Field | Expected input | Guidance |
| --- | --- | --- |
| EV SOC sensor | Percentage sensor | Required for scheduling and charge-rate calibration. |
| EV charging state entity | Entity reporting active charging | Required for planning and command confirmation. A service returning successfully is not proof of charging state. |
| Vehicle target SOC entity | Number, input number, select, input select, or percentage sensor | Required. The live value is the authoritative vehicle target. |
| EV connected entity | Optional vehicle/charger connection state | If mapped, missing or unavailable connection feedback blocks starts. Leave empty if no suitable source exists. |
| EV charger control | Switch or input boolean | Persistent control that enables/disables the charger. |

The mappings above describe legacy single-vehicle mode. With profiles enabled, SOC, target SOC, ready-by and calibration belong to each [vehicle profile](EV-Vehicles); charger connection, charging feedback and policy remain shared.

Use the controls actually exposed by your charger integration. **Keep charger enabled after target SOC** requires a persistent charger switch/input boolean. Separate start/stop and button mappings are retired; reload preserves the stateful control and recovery evidence.

Target SOC is read from the mapped vehicle target, including a read-only percentage sensor. Change the desired target at the vehicle or its source integration. The fallback target option, minimum/maximum EV SOC settings, native Target SOC entity, and `set_ev_target_soc` action have been removed. An invalid or unavailable target blocks planning rather than selecting a guessed fallback.

## Setup

1. Map SOC, active-charging feedback, and vehicle target SOC.
2. Map one persistent charger switch/input boolean for both on and off; optionally map connection feedback.
3. Set **Shared charger power (kW)** and each vehicle’s optional lower **Vehicle charging power override (kW)**. Review the initial SOC-per-kWh estimate under **Advanced calibration**.
4. Set **Default EV ready-by time** and charging preferences.
5. Review charging confirmation, household battery, and grid limits.
6. Enable **EV control** and leave **Automatic control** off while reviewing the plan and safety check.

One planner manages a shared charger with [tracked vehicle profiles](EV-Vehicles). Separate chargers use separate entries; their live grid reservations are coordinated across the household.

## Ready-by and least-cost scheduling

The default ready-by time is **07:00**, interpreted in Home Assistant's timezone, including daylight-saving transitions. Change it in EV settings or persist a new value with:

```yaml
action: ha_energy_planner.set_ev_ready_by
data:
  config_entry_id: YOUR_PLANNER_ENTRY_ID
  ready_by: "07:30"
```

Replace the entry ID; omit it only when exactly one planner is loaded. The old native Ready by entity is retired.

**Prefer one continuous charging session** is on by default. Feasible windows are compared by total energy cost, including partial final slots and the export value forgone when solar is consumed. Configured carbon preferences and ready-by constraints still apply. Once charging is observed, continuous-session commitment prevents forecast revisions from repeatedly splitting the session; the configured maximum import price remains authoritative.

Disable continuous charging to allow separate least-cost intervals. **Earliest charging start** accepts a local time or **None**. **Apply maximum import price** excludes expensive scheduled slots. If a safe schedule cannot meet the target, the plan reports the shortfall or blocker instead of overriding safety limits.

<details>
<summary>Example: ready-by and charging policy settings</summary>

<img src="images/ev-charging-policy.png" alt="EV policy settings with an 08:00 ready-by time, 7 kW charge rate, continuous charging enabled, and price-limit and opportunistic charging switches disabled" width="588">

*These are installation-specific values, including an 08:00 ready-by time rather than the 07:00 default. Daylight, keep-on, and confirmation settings continue further down the form.*

</details>

## Opportunistic and daylight charging

Both options are off by default:

- **Enable opportunistic charging** allows immediate charging while the vehicle needs energy and the current import price is at or below **Opportunistic charging price threshold**. It can use the current interval before the earliest start; subsequent allocations remain subject to the schedule and safety gates.
- **Enable lowest-cost daylight charging** ranks solar-aware effective costs within a complete sunrise-to-sunset forecast. If daylight cannot safely meet the target, the planner retains the ready-by schedule. It does not extend a daylight window across sunset or outrank ready-by constraints.

## Vehicle preconditioning after target SOC

**Keep charger enabled after target SOC** leaves a persistent charger control enabled so vehicle preconditioning can draw power. Enable it only when the vehicle enforces its own target SOC. It confirms the persistent control state, and the planner reserves the configured charger power in battery/grid projections even when the vehicle is not actively charging.

The old duplicate Keep charger on switch is retired; this policy lives in EV settings.

## Confirmation, plug-in auto-start, and recovery

Starts and stops use bounded feedback confirmation. Defaults are a **30-second charging confirmation timeout** and **one additional retry**. A timeout of **0** requests an immediate check. Device-service dispatch itself has a separate 30-second deadline.

When **Automatic control** is armed and **EV control** is enabled, Energy Planner immediately stops charging that a charger starts by itself on plug-in. If the stop cannot be confirmed, it checks again every 30 seconds—even while charging feedback is temporarily unavailable—until charging is confirmed inactive or control is disabled. After a dispatched stop fails, automatic stop commands share a persisted ten-minute backoff across schedule refreshes, auto-start compensation, and reloads. A first stop and explicit manual stops remain available; a confirmed safe stop closes the failure episode. Releasing vehicle policy without a stop preserves the backoff. Checks and local rejections during backoff consume no action allowance. Starts actually issued by Energy Planner or its manual EV controls are ownership-tracked and are not mistaken for plug-in auto-starts; the next plan may start charging again when the current slot calls for it. Delayed or recovered charging feedback is also preserved when the current active plan still requests charging, the same owned charger is enabled, and no EV pause or plan capacity issue blocks it. Expired plans, scheduled stops, changed controls, and ownership without current charging intent do not grant this protection. Enabling control preserves a start just issued by the replan. A stop that sends no command does not create an **EV charging paused** notification.

`SUSPENDED_EV` and `SUSPENDED_EVSE` indicate a connected session without active power delivery. Service acceptance does not independently prove a safe state. Failed or uncertain commands retain ownership and grid reservations until feedback or restoration resolves them.

Turning EV control off blocks new starts immediately and attempts restoration, even when confirmation fails. Inspect feedback and retained recovery evidence before resuming.

## Charge-rate learning and plan visibility

The configured SOC-per-kWh estimate is a bootstrap value. Recorder history of completed charging sessions can calibrate a vehicle-specific rate after at least **one hour of clean charging history**, with a **10% readiness margin**. Learned rates are tied to the charging sensor, SOC sensor, and configured charger power; changing those inputs invalidates their applicability. Trip-history summaries do not replace the authoritative vehicle target.

Use **Current state**, **Next actions**, and the **Plan** calendar. Calendar **EV: Charging window** events show complete contiguous allocated windows, with start, stop, power, and estimated energy in local time. No future charging-window event is shown when no slots are allocated or EV control is off; retained [confirmed history](Plan-Calendar) remains available. The old EV plan/current/next sensors and manual Start/Stop charging buttons are retired.

## Control ownership and action allowance

EV charging uses one **Charger control** switch (or an `input_boolean` helper) for both on and off commands. Separate start/stop controls and button commands are no longer supported. Reloading removes those old mappings while preserving the mapped charger switch and recovery evidence. If only separate controls were configured, select a stateful charger control in **Configure → Planner settings** before enabling EV control. Saved ownership remains pending when its original charger control is missing or cannot be confirmed off.

EV control attempts are limited over a rolling 24-hour window. Configure **Maximum daily EV actions** in the integration settings under **Safety and troubleshooting** (default 10, range 0–48; 0 disables the cap). Existing saved limits are preserved. Starts, stops, dispatched failures and recovery actions count toward the allowance; local rejections before dispatch do not count, and older missing-control retry counts are removed on reload; safety stops remain available. Scheduling reserves the eventual stop as well as the start. An **EV action limit reached** notification means an otherwise feasible schedule was blocked by this allowance and includes the configured and remaining counts.

Uncertain EV delivery contributes no assumed charging progress toward readiness, but a continuing physical command is still costed at its possible power draw, including battery/carbon and emergency-price exposure. A fresh positive power reading takes precedence over an unchanged cumulative energy counter when classifying delivery.

EV sensors with `sampled_at_utc` use that source timestamp for freshness and power-limit confirmation. See [Recovery Diagnostics](Recovery-Diagnostics) for power reservation details, [EV load recovery](EV-Load-Recovery) for consumption outages and Charge now, and [EV charging decisions](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/ev-scheduling.md) for scheduling constraints and measured power limits.

## Related pages

- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Upgrading and Changes](Upgrading-and-Changes)
- [Troubleshooting](Troubleshooting)
