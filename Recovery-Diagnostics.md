<img src="images/banners/recovery-diagnostics.png" alt="Recovery Diagnostics — Understand blockers and restore control safely." width="1200">

# Recovery diagnostics

The **Recovery** sensor explains whether recovery is waiting for a valid consumption
reading, a newer sample, a second advancing sample, a healthy plan, or startup safety
validation. Attributes include the source entity and displayed reading, source sample
timestamp and age, configured maximum sample age, first sample timestamp and age,
required sample advance and pairing window, outage start, plan issues, and startup
check progress and retry interval. The 30-second retry interval is reported only during
active validation/recovery; startup grace uses its displayed deadline. Once the source
samples have been accepted, remaining plan blockers are reported without treating
the accepted pair as a new consumption outage. Ages are evaluated on coordinator updates. A visible
numeric consumption reading does not by itself prove recovery, and a completed startup
recovery does not guarantee that all later inputs remain healthy.

The **Charge now (1 hour)**, **Stop charge now**, and **Resume climate planning**
buttons are removed, including existing entity-registry entries on upgrade. Their
`charge_now`, `cancel_charge_now`, and `resume_climate_planning` integration actions
remain available for automations and Developer Tools.

## Load model stays in learning

Verify Recorder history, the sensor unit, and that the source represents gross household demand rather than solar, energy totals, forecasts, or signed net grid flow.

## Household-load sensor drops out

Inspect the Current load forecast attributes or the diagnostics `load_forecast` section. `fallback_status` shows `active`, `unavailable`, or `not_needed`; `fallback_summary` explains the reason, and `fallback_remaining_seconds` shows the remaining configured grace when the outage start is known. `model_status` on the sensor (`status` in diagnostics) reports model readiness. The default six-hour grace requires a current, quality-approved model with complete coverage; missing entities, invalid readings and expired grace still fail closed.

## Startup climate feedback

Until Home Assistant is running, unattributed main-climate and configured-zone updates do not create manual overrides. Explicit user-attributed changes, the override helper, and the manual-override action remain effective. Physical remote changes without user attribution cannot be distinguished from startup feedback; use the override helper during startup. Normal detection resumes immediately when Home Assistant is running, independently of the recovery warm-up. Existing overrides are preserved.

## Startup warm-up

Fallback notifications and automatic-control startup validation wait up to 30 minutes for upstream integrations. Unsafe actions remain blocked immediately. All device service targets (including EV, Enphase, climate and helper entities) are checked immediately before dispatch. Missing or unavailable targets wait for recovery; unknown controls also wait, except buttons that have never been pressed. Weather forecasts are requested only when the configured weather entity is available (unknown current conditions still allow forecasts); any cached fallback remains subject to its freshness limit.

## Input availability warnings

Warnings identify the issue code and configured entities. During Home Assistant startup, missing-input warnings have a bounded 30-minute grace period; safety gates still apply immediately. The grace applies only to inputs missing on the first refresh. Inputs that remain missing after the grace period warn once; new outages and repeat outages after an input recovers warn immediately, even while other inputs are still starting. Each warned input logs once on loss and once on recovery, including its full observed outage duration. Reason changes are logged at info level and preserve the outage start; recovery requires every issue for that input to clear. Unrecognised issue text is omitted from logs.

## Solar forecasts near midnight

Configure both today and tomorrow forecasts. Freshness follows the forecast intervals used by planning, including the final interval through its end and validated tomorrow coverage after rollover. Missing or expired coverage still blocks unsafe plans. Untimestamped values remain subject to the entity freshness timeout even when mixed with malformed dated records.

## Automatic control is on but Armed is off

Check Current state, Next actions, active pauses, and the output of Run safety check or `ha_energy_planner.run_preflight`.

## No action is planned

Confirm the relevant device-control switch is on and that the required tariff, PV, load, SOC, presence, and device inputs are current.

## Climate lifecycle

Active tariff cycles retain their original time grid across refreshes and restarts, but always revalidate against fresh timestamped prices. Successful takeover retains the original main target; release restores that target and dependent zone targets before closing dampers or shutting down the main unit. Real manual changes still supersede the corresponding saved state.

## HVAC power source type

Auto leaves unproven sources unknown; Measured declares a physical power measurement; Estimated supports legacy thermal planning. Known synthetic sources, including fixed Powercalc, always remain estimated and report a conflict if declared Measured. Estimated or unknown watts cannot validate economic savings. Initial learning uses passive history and does not withhold eligible legacy preconditioning for intentional observations.

## Zone temperatures and timing

Configure → Zone temperatures selects one sensor or existing average helper per zone. Mapped readings drive completion and comfort protection in both planning policies; the raw Daikin reading remains separate. Explicit sensor failures prevent takeover and release affected ownership. The initial lead defaults to 90 minutes; qualified heating/cooling rates can extend it up to the default 180-minute maximum. Learning is on by default but rates require their own evidence. Partial preconditioning reports the predicted target shortfall. Coast checks use each room's bounds and passive drift; disabling temperature learning preserves qualified measured-load estimates. Shared load learning uses evidence from all rooms without counting the same measurement twice.

## Climate learning and decisions

Economic-model readiness is separate from legacy preconditioning. Decision summary and exported diagnostics expose lifecycle identity, transition reason, measured-power eligibility, observation qualification, per-mode validation progress and rejection counts, override attribution, and unresolved restoration settings. A dedicated climate audit retains 100 deduplicated records for 30 days across restarts, independently of other devices. During initial learning, legacy rejection reasons remain visible instead of being replaced by a generic learning message.

## Pending climate restore

Plan health reports degraded while a failed climate restore remains in durable ownership, with `pending_hvac_restore` identifying unresolved zone targets, main target, and automations. An off zone without a target, or a saved target outside its current bounds, waits without repeated invalid temperature commands. Other restorable zones and automations are released; the original target remains saved and is retried when compatible state returns. An already-observed saved target confirms recovery even if the current bounds would reject a new command. The planner does not clamp that target or turn a zone on just to restore it. Input health and confidence remain separately visible.

## Interrupted climate acquisition

A failed scheduler guard cannot prevent shutdown to the captured off baseline after an exception or cancellation. A confirmed shutdown stays recorded through acquisition rollback, so hidden zone targets do not cause another power cycle. Recovery confirms already-restored main and zone targets without restarting the unit. Genuine manual changes take precedence and retire the superseded command's feedback expectations.

## A device command fails or is not confirmed

Turn off Automatic control, run `ha_energy_planner.restore_safe_state`, and verify the mapped services and feedback entities.

## Control should stop immediately

Turn off the relevant device-control switch or Automatic control. Use `ha_energy_planner.pause_control` for a bounded pause.

## Multiple entries call the wrong planner

Pass the intended `config_entry_id` to the action.

## Preconditioning did not run

Open **Decision summary → climate → preconditioning** for the current status, blocker, next start, candidate measurements, and retained missed window. See [climate decision explanations](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/climate-decisions.md#why-preconditioning-did-not-run).

## More evidence is needed

Download diagnostics from the integration page or run `ha_energy_planner.export_support_bundle`. Secrets, raw AI content, and unnecessary location history are excluded.

Device service dispatch is limited to 30 seconds per call, including restoration.
A timeout can occur after a device accepted the command; the planner retains
ownership evidence until state is reconciled. Weather requests have a ten-second
deadline and use a still-fresh cache when available. Recorder training runs in
the background, publishes only for the current configuration, and backs off
failed EV history imports for 15 minutes. Plans remain subject to the existing
input-health and control safety gates while training is pending.

Climate readback timeouts retain the original two-minute command feedback window.
Delayed matching thermostat feedback does not create a manual hold; user changes,
conflicting controls, superseding commands and expired expectations retain their
normal override handling. EV start confirmation and retries respect the charging
lease deadline, with a safe stop required if a dispatched start expires.

After a main thermostat temperature is first confirmed, its exact automatic zone
bounds clamp can settle for 150 seconds after confirmation, capped at three minutes
from command issuance. Direct thermostat feedback and unconfirmed commands retain
their original two-minute window. Repeated confirmations and no-op refreshes do
not renew the zone window; explicit user actions and conflicting changes still
trigger manual override. Missing zone telemetry can recover to the exact clamp
using the captured target and current thermostat readback. Combined or split mode
and target feedback requires a confirmed activation command in the same transaction,
including when the target arrives first or feedback carries that activation's
parent context. Later off or conflicting mode commands retire older activation
evidence, including across restore transactions; dispatch failures cannot revive
it. A temperature command alone cannot turn an off zone on. Unknown targets without
a captured or owned baseline remain subject to normal override handling.

EV sensors with `sampled_at_utc` use that source timestamp for freshness and
power-limit confirmation. Invalid or stale source timestamps cannot be replaced
by a newer Home Assistant report time. Fresh measured EV power above the
configured rate raises the retained grid reservation; lower or missing readings
alone do not release that capacity. Rejected starts retain concurrently observed
load without reserving an unissued increase. Capacity events still request a
safety refresh if their initial persistence attempt fails; command durability
checks remain in force.
Command confirmations are applied before notification and ledger waits, preserving
newer measured load received during those waits.
Power listeners retain each event's reading even when nested Home Assistant
dispatch has already published another value; older samples cannot undo a newer
confirmed power reduction.

Storage errors block new device acquisitions until recovery evidence is successfully written. Check disk space and Home Assistant storage permissions if a save fails. Startup recovery waits 30 seconds between unexpected failures. Use the restore action for existing ownership and verify device feedback before resuming control.

## Legacy vehicle-target migration repair

If an older configuration cannot migrate because its vehicle target-SOC entity is missing, open **Settings > System > Repairs** and select the target entity. Existing settings and recovery data are preserved. Repairs retries migration immediately through Home Assistant's public API. Reconfigure also accepts the corrected target and directs you to Repairs. Enable disabled entries before repairing them.

## Related pages

- [Troubleshooting](Troubleshooting)
- [EV charging during consumption outages](EV-Load-Recovery)
- [Safety and Production](Safety-and-Production)
