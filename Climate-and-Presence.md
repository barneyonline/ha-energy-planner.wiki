<img src="images/banners/climate-and-presence.png" alt="Climate and Presence — Comfort-aware planning for your home." width="1200">

Use **Configure → Climate and presence** for thermostat, zone, presence, comfort, and manual-override settings. Climate and Presence are now sections of one planner entry, not separate devices.

## Inputs

| Field | Input | Guidance |
| --- | --- | --- |
| Daikin Climate | Main `climate` entity | Must expose enough mode and target state for safe takeover and restoration. |
| Occupied Low Temperature / Occupied High Temperature | `input_number` helpers | Lower and upper comfort targets. |
| People | One or more `person` entities | Any person home means occupied; all away means away. Unknown presence blocks occupancy-dependent HVAC actions. |
| Daikin Power Sensor | Optional measured power in W/kW/MW | Supports thermal learning and load separation. |
| Weather Forecast | Optional `weather` entity | For Bureau of Meteorology select **Hourly**. |
| Climate Automations | Optional automation entities | Paused during takeover, including cancellation of in-flight automation actions, and restored on release. |
| Climate Zones | Optional switches, input booleans, or climate entities | Switches/helpers are enabled and restored; zone thermostat targets are synchronized only when explicitly enabled. |
| Scheduler Change Helper | Optional `input_boolean` | Configure together with the timer below, or leave both empty. |
| Climate Scheduler Guard Timer | Optional `timer` | Paired guard for an external schedule-versus-manual classifier. |
| Manual Override Helper | Optional `input_boolean` | On immediately releases and blocks planner HVAC control for the configured bounded duration. |

Map only zones and automations this planner should own. An actuator already controlled by another Energy Planner entry cannot be selected again.

<details>
<summary>Example: thermostat, weather, automation, and zone mappings</summary>

<img src="images/climate-settings.png" alt="Climate settings mapping a Daikin thermostat, measured power, hourly weather, climate automations, and a zone" width="588">

*Example mappings for one installation. The remaining zones, scheduler guard pair, comfort helpers, and policy settings continue below the captured area.*

</details>

## Tariff preconditioning and coasting

Climate planning follows a persisted lifecycle:

1. **Precondition:** heat toward the high comfort target or cool toward the low target before a worthwhile expensive tariff period.
2. **Peak coast:** use the opposite comfort boundary to reduce demand during the expensive period.
3. **Release:** return still-owned thermostat, zone, and automation state when the period ends or safety conditions require it.

Price differences, thermal feasibility, forecast quality, comfort bounds, presence, minimum cycle/rest time, and command caps all affect eligibility. A missed start can use the remaining contiguous lower-price window if still feasible. No economical, thermally feasible window is a normal result, not necessarily a configuration fault.

**Precondition while away** is off by default. Enabling it permits only the tariff precondition/coast lifecycle with known away occupancy; it does not authorize arbitrary HVAC-on actions while away. Away-off and minimum rest time still apply.

Enable **Climate control**, keep **Automatic control** off, and inspect **Next actions** and the **Plan** calendar before allowing automatic commands. Their evidence includes local tariff times, phase, mode, target, zones, and thermal feasibility.

## Main thermostat and zones

The planner turns on an off main thermostat, confirms operating mode, then applies and confirms the main target. It captures restorable main state before takeover.

**Synchronise configured zone temperatures** is off by default. When enabled, at least one zone `climate` entity is required. The planner confirms the main target first, allowing Daikin to update subordinate temperature bounds, then applies that target to configured zone thermostats. When disabled, zone thermostat targets stay unchanged; mapped zone switches/helpers can still be controlled and restored.

The earlier **Precondition configured zones only** behavior is retired. Main-target changes are always part of tariff preconditioning. Missing main rollback targets block new takeover in every configuration; off zones with no finite target are deferred from temperature synchronization while eligible main controls and zones remain available. A later takeover can synchronize a recovered zone. Independent eligible EV control can continue.

## Manual override and scheduler guards

Manual thermostat mode, target, or relevant auxiliary-control changes create a bounded override. Zone target changes also participate. Planner feedback is matched to the actual commanded state and context so expected main/zone updates do not appear manual; a different user change remains authoritative.

A manual change supersedes the affected saved rollback state. Later release preserves the user's setting while restoring only the remaining planner-owned zones and automations. This ownership evidence survives restarts.

If you use an external manual-change classifier, map both **Scheduler Change Helper** and **Climate Scheduler Guard Timer**. Energy Planner starts and confirms the guard before takeover, commands, rollback, and release. An incomplete pair is rejected during configuration; unavailable guard state blocks the actuator path. Leave both empty if you do not use such a classifier.

The **Manual Override Helper** immediately releases HVAC ownership without releasing EV or Enphase ownership. Its on state is cleared after **Manual HVAC override duration**, default **60 minutes**. A service can also set a bounded override:

```yaml
action: ha_energy_planner.set_manual_hvac_override
data:
  config_entry_id: YOUR_PLANNER_ENTRY_ID
  duration_minutes: 120
  reason: manual_evening_adjustment
```

Replace the entry ID or omit it when only one planner is loaded. The service accepts **1–1440 minutes**.

## Weather and thermal learning

Hourly forecasts are retrieved through Home Assistant's `weather.get_forecasts`. Requests have a **10-second deadline**; a still-fresh cache can be used before legacy-attribute or current-point fallbacks. Evidence reports the actual source and coverage. Naive timestamps are interpreted in the Home Assistant timezone.

Thermal learning uses indoor temperature, HVAC mode, and measured power, with spaced samples, plausible-rate checks, and bounded robust statistics. Frequent replans do not prevent eligible five-minute thermal samples from maturing. Invalid or non-finite evidence cannot become a learned control assumption.

## Restoration

Turning off Climate control or Automatic control blocks new takeover and attempts restoration. Safety release remains eligible after disarm, degraded inputs, or action-cap exhaustion. A release/no-op does not consume the daily climate command allowance.

Unconfirmed thermostat or zone restoration retains evidence for retry. Disarming attempts restoration of owned zones and automations before saving disarmed state, so storage failure cannot prevent that attempt. Check device feedback if restoration or persistence reports an error.

## Command confirmation and scheduler guard expiry

When scheduler-classifier helpers are configured, Energy Planner checks both the scheduler flag and a finite timer before every climate, zone-actuator or configured automation write. Coverage lasts through that command's original 180-second reconciliation deadline plus 10 seconds for the external classifier's trigger and settling steps (rounded up with one second of timer handling margin). Sequential writes renew coverage as needed; read-only polling and refreshes with no service writes do not. Reload recovery covers only the original remaining lease. A longer active shared timer is preserved, and completion, failure and cancellation leave its finite expiry to clear the classifier flag. An active timer without a readable expiry blocks ordinary writes. Existing emergency shutdown after an exception still attempts the guard and can return a previously-off head to off when helpers fail. Explicit user-attributed changes still supersede immediately through the existing override paths.

An already-off automation is skipped only when Home Assistant explicitly reports zero running actions; missing or positive action counts still receive `stop_actions`. Cancellation before climate dispatch removes the unsent intent. If guard setup fails while recovering an already issued command, read-only reconciliation still waits for its original confirmation or expiry before restoration can proceed. Guard setup time consumes that original lease; a matching snapshot first checked at or after expiry is recorded as unconfirmed.

Daikin commands initially wait 30 seconds for authoritative feedback. An uncertain command then enters readback reconciliation until at most 180 seconds after its original issue time, requesting a device refresh every 30 seconds without resending the write. A service timeout also follows this path because the device may already have accepted the command. The original restoration settings, command deadline and activation evidence are saved before dispatch; after reload, recovery reconciles that command before restoring the saved settings. Failed recovery retains the latest pending command and does not reinstate an intent that has already settled. During the bounded mode transition, an unattributed change to the requested mode may restore its remembered temperature within captured device bounds (or matching coupled-zone bounds). Once the mode is confirmed, the planner applies its separate target. Each zone target is confirmed before another zone is commanded. Restoration waits for an already accepted mode change to settle before returning to the original settings. Confirmed commands retain their shorter attribution window. Explicit user changes, unrelated automation contexts, standalone target changes and superseded commands retain their normal override handling. Diagnostics expose the outstanding command and its deadline; expiry fails the acquisition and attempts restoration with unresolved settings retained for recovery.

## Learning, room temperatures and decision evidence

The default **Manual HVAC override duration** is 60 minutes. Genuine manual changes temporarily block planner control; existing saved durations are preserved. Planner-owned feedback should not create a hold.

The default **Maximum daily climate actions** is 12 in the same settings section (range 0–48; 0 disables the cap). Existing saved climate limits are preserved.

Main-unit shutdowns during release or settings recovery can also switch zone climates off and remove their targets. Those expected updates are treated as planner feedback only during the shutdown command and confirmation window; user-attributed changes and conflicting targets still trigger manual protection.



Configure **Zone temperatures** to use one sensor or existing average helper per zone. Mapped readings drive completion and comfort protection; explicit failures prevent takeover and release affected ownership. Default lead is 90 minutes, with qualified heating/cooling rates allowed up to 180 minutes without replacing saved settings. Partial preconditioning reports predicted shortfall. Each room retains its own comfort and coast limits. Disabling temperature learning preserves qualified measured-load estimates; shared load evidence is not counted twice.

Economic learning is separate from legacy tariff eligibility. Auto, Measured and Estimated HVAC power provenance distinguish physical measurements from synthetic sources; estimated or unknown power cannot validate economic savings. A dedicated climate audit retains 100 deduplicated records for 30 days. See [climate decision policy and missed-window explanations](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/climate-decisions.md), and [Recovery Diagnostics](Recovery-Diagnostics) for startup feedback, pending restoration and interrupted acquisition.

## Related pages

- [Setup and Configuration](Hub-and-Input-Setup)
- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
