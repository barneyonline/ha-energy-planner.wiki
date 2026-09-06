<img src="images/banners/climate-and-presence.svg" alt="Climate and Presence banner" width="100%">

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

The earlier **Precondition configured zones only** behavior is retired. Main-target changes are always part of tariff preconditioning. Missing main rollback targets block new takeover in every configuration; missing synchronized zone targets also block takeover when synchronization is enabled. Independent eligible EV control can continue.

## Manual override and scheduler guards

Manual thermostat mode, target, or relevant auxiliary-control changes create a bounded override. Zone target changes also participate. Planner feedback is matched to the actual commanded state and context so expected main/zone updates do not appear manual; a different user change remains authoritative.

A manual change supersedes the affected saved rollback state. Later release preserves the user's setting while restoring only the remaining planner-owned zones and automations. This ownership evidence survives restarts.

If you use an external manual-change classifier, map both **Scheduler Change Helper** and **Climate Scheduler Guard Timer**. Energy Planner starts and confirms the guard before takeover, commands, rollback, and release. An incomplete pair is rejected during configuration; unavailable guard state blocks the actuator path. Leave both empty if you do not use such a classifier.

The **Manual Override Helper** immediately releases HVAC ownership without releasing EV or Enphase ownership. Its on state is cleared after **Manual HVAC override duration**, default **120 minutes**. A service can also set a bounded override:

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

## Related pages

- [Setup and Configuration](Hub-and-Input-Setup)
- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
