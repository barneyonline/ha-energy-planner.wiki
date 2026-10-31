<img src="images/banners/safety-and-production.png" alt="Safety and Production — Review, arm, pause and recover safely." width="1200">

Use **Automatic control**, the individual device-control switches, **Armed**, and **Mode** to operate the current integration. The old Enabled and Dry run switches are retired; review planning is the normal way to validate behavior before enabling automatic control.

## Review before control

1. Map energy inputs, device controls, feedback, and realistic operating limits.
2. Enable **Climate control**, **EV control**, **Enphase Profile control** or **Enphase Export Limit control** for the areas you intend to evaluate. All are off by default.
3. Leave **Automatic control** off.
4. Review **Current state**, **Next actions**, **Plan health**, model coverage, and the **Plan** calendar across household conditions.
5. Allow at least **three healthy review cycles** with current configuration evidence and, for forecast-dependent control, a usable load model. Export-only review uses its own [tariff and feedback requirements](Enphase-Export-Limit).
6. Run `ha_energy_planner.run_preflight` and resolve its blocking checks.
7. Turn on **Automatic control** when the plan and mapped device behavior are understood.

Automatic control performs guarded activation. An early activation attempt can report incomplete review progress instead of arming. The old Dry-run comparison and Production readiness sensors are no longer available; use the current entities and safety-check response.

Review planning does not acquire device control, but releasing previously owned equipment remains possible. Turning off a control is therefore also a restoration operation, not a promise of zero service calls.

## Intent, authority, and mode

| Surface | Meaning |
| --- | --- |
| Automatic control | Retained operator request for active operation. |
| Armed | Effective authority to issue commands, subject to each action's runtime checks. |
| Mode: `review` | Reviewing plans without effective active control. |
| Mode: `recovery` | Automatic-control startup recovery is in progress. |
| Mode: `active` | Effective automatic control is active. |

Normal commands require current safe evidence, relevant device control enabled, effective arming, no applicable pause/override, usable controls and feedback, and hard constraints rechecked immediately before execution. New ownership also requires a confirmed durable storage write before sending commands.

Preflight checks current inputs, enabled device capabilities, service availability, Recorder/model readiness, plan health, pauses, and reviewed production evidence. Only selected control areas must be ready. An EV-only fault or pause need not block eligible climate control; unsafe shared energy inputs still affect dependent areas. Optional AI readiness does not block deterministic control.

<img src="images/safety-check-result.png" alt="Preflight passed notification reporting active control ready, with an advisory that the planner is no longer in the default first-run safe mode" width="487">

*Example safety-check notification from an active installation. The safe-first-run item is marked advisory, so it can appear under Failing checks while the overall result is passed. Read the overall result and distinguish advisory items from blocking failures.*

## Stop, pause, and restore

Turning off **Automatic control** or an individual device-control switch blocks new control and attempts restoration. A device switch stays off even if restoration fails, leaving recovery evidence visible for retry. Turning off one area does not turn off unrelated selected areas.

Pause a selected area for a bounded duration:

```yaml
action: ha_energy_planner.pause_control
data:
  config_entry_id: YOUR_PLANNER_ENTRY_ID
  asset: ev
  duration_minutes: 60
  reason: user_pause_ev
```

Accepted assets are **`all`**, **`ev`**, **`daikin`** (climate), **`enphase`** (profiles), and **`enphase_export_limit`**. Duration is **1–10080 minutes**. Use `resume_control` with the intended `asset` to clear its active pause; expired pauses are inactive even if their historical reason remains visible. The former one-hour/four-hour pause buttons are retired.

If behavior is wrong:

1. Turn off **Automatic control** or the affected device-control switch.
2. Run **Restore safe state**.
3. Verify actual EV, Enphase, main thermostat, zone, and automation states.
4. Export a support bundle and resolve the reported cause before resuming.

```yaml
action: ha_energy_planner.restore_safe_state
data:
  config_entry_id: YOUR_PLANNER_ENTRY_ID
  reason: user_restore
```

Restoration retains unresolved ownership until it is confirmed. A service timeout can happen after a device accepted the command. Safety stops/releases remain eligible in conditions that block normal starts; confirmation and retained recovery evidence still matter.

## Restart and recovery

Previously active installations retain Automatic control intent across Home Assistant restart. Eligible entries can resume Armed immediately under the existing runtime gates, with a **ten-minute startup safety grace** beginning when Home Assistant reaches `RUNNING`.

If validation is unsafe at the deadline, the planner disarms and restores devices while retaining the Automatic control request. Recovery retries at bounded intervals, requires **three consecutive healthy checks**, and resets progress after an unhealthy check. Unexpected recovery failures back off **30 seconds**. A temporary pause that blocks all enabled areas can retain a recovery handoff and resume after the pause clears.

An operator stop, changed configuration, or explicit arm/disarm supersedes the old recovery attempt. Whole-system shutdown preserves ownership and EV reservations; reload/removal attempts restoration and drains old work before teardown. Do not toggle Automatic control merely to clear a Recovery label; inspect its evidence first.

## Storage and command failures

Before acquiring EV, HVAC, or Enphase control, the integration must confirm that recovery metadata reached Home Assistant storage. Failed writes block new acquisitions and remain pending for retry. Shutdown-deferred writes must be flushed before granting command authority.

Restoration remains available when saving fails. Disarming restores planner-owned HVAC zones and automations before saving the disarmed state; a subsequent save failure is still reported and retryable. Correct disk capacity or storage permissions, verify device feedback, and retry the reported recovery path.

Device-service dispatch, including restoration, has a **30-second deadline**. Unconfirmed commands retain ownership and capacity evidence rather than assuming success or rollback. EV feedback confirmation has separate timeout/retry settings; see [EV Charging](EV-Charging#confirmation-plug-in-auto-start-and-recovery).

## Advanced controls and safety bypass

Advanced replan, safety-check, arm/disarm, and resume buttons are disabled by default in the entity registry. Enable them if needed or use the actions below. Manual arming still requires current preflight and reviewed evidence; changed policy/mappings can invalidate that evidence.

**Configure → Safety and troubleshooting → Bypass safety gates** is off by default. It waives the household-load 90% coverage threshold and production preflight/review requirements for arming, reducing protection. Device selection, command execution, service errors, and feedback confirmation remain enforced. Leave it off for normal operation and fix the reported source problem.

Notification controls do not weaken safety gates. Repeated actionable alerts are deduplicated, and startup alerts wait until Home Assistant is running. Explicit safety-check button presses still report success or failure.

## Home Assistant actions

All actions use the `ha_energy_planner` domain. Replace `YOUR_PLANNER_ENTRY_ID` in examples; omit `config_entry_id` only when exactly one planner is loaded. Reason fields should contain compact audit codes, not private free-form notes.

| Action | Purpose / additional fields |
| --- | --- |
| `replan` | Request an immediate refresh. |
| `run_preflight` | Return readiness checks without issuing device commands. |
| `export_diagnostics` | Return redacted diagnostic state. |
| `export_support_bundle` | Return preflight and redacted diagnostics. |
| `restore_safe_state` | Restore planner-owned devices; optional `reason`. |
| `pause_control` | Required `duration_minutes`; optional `asset` and `reason`. |
| `resume_control` | Clear the selected pause; optional `asset` and `reason`. |
| `resume_climate_planning` | Clear manual climate helper/internal holds and return fresh status; caps and safety gates still apply. |
| `charge_now` | Manual EV charging for `duration_minutes` (1–240), retaining capacity, connection, target and charger checks. |
| `cancel_charge_now` | Confirm an EV stop and hold charging off for one hour. |
| `set_ev_ready_by` | Required local `ready_by` time; persisted. |
| `set_manual_hvac_override` | Required `duration_minutes` (1–1440); optional `reason`. |
| `arm_production_control` | Advanced guarded arming; optional `reason`. |
| `disarm_production_control` | Advanced disarming; optional `reason`. |

Capture returned evidence in an automation or script with `response_variable`:

```yaml
action: ha_energy_planner.export_support_bundle
data:
  config_entry_id: YOUR_PLANNER_ENTRY_ID
response_variable: planner_support
```

The bundle includes bounded plan, input/model, ownership, production, recovery, AI, and execution-audit evidence. Review it for household details before sharing. See the current [action definitions](https://github.com/barneyonline/ha-energy-planner/blob/main/custom_components/ha_energy_planner/services.yaml).

## Allowances and confirmed history

See [Action Allowances](Action-Allowances) for rolling 24-hour accounting, policy edits and fresh Resume climate planning results; [Plan Calendar](Plan-Calendar) for durable confirmed activity; and [EV load recovery](EV-Load-Recovery) for bounded conservative charging during consumption outages. The removed Charge now, Stop charge now and Resume climate planning buttons remain available as integration actions.

## Related pages

- [Setup and Configuration](Hub-and-Input-Setup)
- [Troubleshooting](Troubleshooting)
- [Upgrading and Changes](Upgrading-and-Changes)
- [Development](Development)
