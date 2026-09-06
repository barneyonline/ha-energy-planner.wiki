<img src="images/banners/ev-charging.svg" alt="EV Charging banner" width="100%">

Energy Planner schedules and controls charging directly through Home Assistant. A separate EV Smart Charging integration is no longer required. Use **Configure → EV charging** for all EV mappings and charging policy.

## Required inputs and controls

| Field | Expected input | Guidance |
| --- | --- | --- |
| EV SOC sensor | Percentage sensor | Required for scheduling and charge-rate calibration. |
| EV charging state entity | Entity reporting active charging | Required for planning and command confirmation. A service returning successfully is not proof of charging state. |
| Vehicle target SOC entity | Number, input number, select, input select, or percentage sensor | Required. The live value is the authoritative vehicle target. |
| EV connected entity | Optional vehicle/charger connection state | If mapped, missing or unavailable connection feedback blocks starts. Leave empty if no suitable source exists. |
| EV charger control | Switch or input boolean | Persistent control that enables/disables the charger. |
| EV charger start control / EV charger stop control | Separate switch, button, input boolean, or input button controls | Alternative start/stop path; provide a usable stop path. Stateless buttons may show `unknown` and remain callable. |

Use the controls actually exposed by your charger integration. **Keep charger enabled after target SOC** requires a persistent charger switch/input boolean; a start/stop-only mapping cannot support it.

Target SOC is read from the mapped vehicle target, including a read-only percentage sensor. Change the desired target at the vehicle or its source integration. The fallback target option, minimum/maximum EV SOC settings, native Target SOC entity, and `set_ev_target_soc` action have been removed. An invalid or unavailable target blocks planning rather than selecting a guessed fallback.

<details>
<summary>Example: vehicle feedback and charger mappings</summary>

<img src="images/ev-inputs.png" alt="EV input settings showing vehicle SOC and target SOC, charger connector status, plugged-in feedback, persistent charger control, and a separate start control" width="588">

*Example vehicle and IQ EV Charger mappings. The stop-control selector continues below the captured area; configure and verify the complete stop path for your charger.*

</details>

## Setup

1. Map SOC, active-charging feedback, and vehicle target SOC.
2. Map a persistent charger control or separate start/stop controls; optionally map connection feedback.
3. Set **EV charge rate (kW)** to the expected charging power and review **Bootstrap EV SOC gained per kWh**.
4. Set **Default EV ready-by time** and charging preferences.
5. Review charging confirmation, household battery, and grid limits.
6. Enable **EV control** and leave **Automatic control** off while reviewing the plan and safety check.

One named planner entry manages one EV. For multiple vehicles, use separate entries with separate charger actuators. Their live grid reservations are coordinated across the household.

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

With **Automatic control armed** and **EV control on**, charging initiated by the charger on plug-in is stopped immediately. Unconfirmed stops retry every **30 seconds**, including through temporarily unavailable feedback, until charging is confirmed inactive or control is disabled. Planner-issued starts are tracked so they are not treated as unsolicited charging. The next plan can start charging again when the current slot calls for it.

`SUSPENDED_EV` and `SUSPENDED_EVSE` indicate a connected session without active power delivery. Momentary stop buttons do not independently prove a safe state. Failed or uncertain commands retain ownership and grid reservations until feedback or restoration resolves them. Other recovery stops use their own bounded retry/backoff policy; the 30-second plug-in compensation loop is not a general retry interval for every fault.

Turning EV control off blocks new starts immediately and attempts restoration, even when confirmation fails. Inspect feedback and retained recovery evidence before resuming.

## Charge-rate learning and plan visibility

The configured SOC-per-kWh estimate is a bootstrap value. Recorder history of completed charging sessions can calibrate a vehicle-specific rate after at least **one hour of clean charging history**, with a **10% readiness margin**. Learned rates are tied to the charging sensor, SOC sensor, and configured charger power; changing those inputs invalidates their applicability. Trip-history summaries do not replace the authoritative vehicle target.

Use **Current state**, **Next actions**, and the **Plan** calendar. Calendar **EV: Charging window** events show complete contiguous allocated windows, with start, stop, power, and estimated energy in local time. No charging-window event is shown when no slots are allocated or EV control is off. The old EV plan/current/next sensors and manual Start/Stop charging buttons are retired.

## Related pages

- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Upgrading and Changes](Upgrading-and-Changes)
- [Troubleshooting](Troubleshooting)
