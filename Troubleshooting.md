<img src="images/banners/troubleshooting.png" alt="Troubleshooting — Understand the evidence. Find the next step." width="1200">

Start with **Current state**, **Next actions**, **Plan health**, **Load forecast coverage score**, and `ha_energy_planner.run_preflight`. Entity IDs depend on the planner name and registry history; use your actual entities.

## Old wiki controls or devices are missing

Current releases use a named entry with a planner device, sibling vehicle profiles and central **Configure** options. Separate planning-area devices, Enabled/Dry run/AI enabled switches, Dry-run comparison, Production readiness, and per-area plan sensors are retired.

Use **Automatic control**, individual device-control switches, **Armed**, **Mode**, and the **Plan** calendar. Advanced buttons are disabled by default; enable them in the entity registry or use their actions. See [Upgrading and Changes](Upgrading-and-Changes).

## Installation or upgrade fails

Home Assistant **2026.12.0** or newer is required. Restart after installing. Repair missing legacy EV target mappings through **Settings → System → Repairs**; migration retries immediately and preserves settings and recovery data. Reconfigure accepts the target and directs you to Repairs. Enable disabled entries first. Do not delete the entry or storage to bypass migration.

## Load model stays in learning

Check that **Household load sensor** is:

- Gross measured household consumption in **W, kW, or MW**.
- Included in Recorder with sufficient retained history.
- Not a forecast, cumulative energy total, PV sensor, or signed net-grid flow.
- Providing valid, reasonably continuous numeric samples with correct historical units.

At least **three qualifying local days** are required, with **80% valid cleaned 15-minute buckets** per qualifying day, adequate clock-bucket observations, holdout validation, and **90% conservative-bound coverage**. Three calendar days alone may not be enough.

Inspect the coverage sensor's latest-attempt and active-model details. Training runs in the background; an entity still loading at startup is retried when it appears. Do not repeatedly change mappings to force readiness. See [Energy Planning](Energy-Planning#built-in-household-load-forecast).

## Forecast quality or coverage is poor

Current versions show categorical data-quality evidence and corrective steps rather than the old standalone Confidence breakdown sensor. Check actual timestamps, units, forecast age, internal gaps, and horizon coverage.

For Solcast, choose **Forecast Today** and optionally **Forecast Tomorrow** under **PV forecast sources**, in that order. Peak Forecast Today and current-point-only sensors do not provide a safe full forecast. A combined Today/Tomorrow template is unnecessary when the second input is mapped.

The default horizon is 12 hours: at least 12 continuous hours is healthy coverage, 8–under 12 degraded, and under 8 unsafe. The built-in load forecast replaces external load forecasts. HAEO/HAFO configuration and `haeo.optimize` are no longer part of Energy Planner.

For weather, use an hourly entity where available. Evidence distinguishes the hourly service response from cached, legacy, or point fallbacks.

## Household-load sensor is briefly unavailable

Use the six-hour default (up to 24 hours) only with a quality-approved load model and conservative capacity. Stale numeric samples do not renew the outage budget. See [EV load recovery](EV-Load-Recovery) and the [Recovery sensor](Recovery-Diagnostics) for advancing-sample acceptance and remaining deadlines.

## Automatic control is on but Armed is off

Automatic control records intent; Armed reports effective command authority. Inspect:

- **Mode** for `recovery` versus `review`.
- Current preflight failures and shared input/model health.
- The selected device controls and their mappings/feedback.
- Active pauses or manual overrides.
- Missing healthy review cycles or configuration/model changes that invalidated reviewed evidence.
- Storage failures or unresolved device restoration.

Check **Recovery** for pending areas, input age and schedule status. Unaffected areas can run in **Active (Partial)**. If an upgrade retired your safety bypass, resolve preflight issues before enabling **Automatic control**.

## No planned actions or calendar events

Enable the relevant **Climate control**, **EV control**, or **Enphase Profile control** switch to include that area in review plans. Disabled areas are omitted from Current state, Next actions, and the calendar.

Then check whether any action is worthwhile and feasible. The EV may already meet its live target, price limits may exclude charging, or climate may have no thermally useful low-price window. **Decision summary** contains accepted/rejected evidence; absence of an action is not automatically a fault. Use `ha_energy_planner.replan` for an immediate refresh after fixing inputs.

## EV will not start, stop, or meet its target

Verify the stateful charger switch, live vehicle SOC/target, identity, ready-by, tariff policy, capacity and action allowance. Separate start/stop buttons are retired. [EV Charging](EV-Charging), [Vehicle Profiles](EV-Vehicles) and [Action Allowances](Action-Allowances) describe current behavior. A dispatched stop failure shares a ten-minute backoff; readback checks do not prove a new command was sent.

## Climate takeover or restoration is blocked

Check the main thermostat's current mode and restorable target, comfort helpers, presence, and manual overrides. If zone synchronization is on, each configured zone thermostat also needs a restorable target.

Configure both **Scheduler Change Helper** and **Climate Scheduler Guard Timer**, or leave both empty. Unavailable mapped guard state blocks actuator commands. Synchronization always applies and confirms the main target first; the old zone-only preconditioning behavior is removed.

Unexpected user target/mode changes supersede planner ownership and must be preserved. Inspect unresolved rollback evidence rather than repeatedly forcing takeover. A climate-specific rollback-target fault does not inherently block independent EV control.

## Enphase profile is unavailable during startup

A still-loading profile entity does not require restoration when Energy Planner owns no profile. If ownership exists, verify the source integration, mapped options, and actual device profile; unresolved restoration remains actionable. The captured original profile must be preserved until restoration is confirmed.

## AI scheduling is waiting

Check [Decision source and provider selection](Enphase-and-AI#ai-setup), then **Recovery** and **Next actions**. At least one enabled area needs eligible inputs. Pending gateway confirmation can delay a request. A rejected schedule cannot authorise commands. Check recent decisions and execution results in diagnostics before using **Replan**.

## Explain is unavailable, missing, or rejected

Configure an **AI Task provider** under **Planner settings → AI and notifications** and verify `ai_task.generate_data` exists. Conversation-only agents are unsupported. A new AI Task in `unknown` state can be used immediately; missing or `unavailable` providers remain blocked.

Press **Explain** to request advice. It does not run automatically. Each press reports its outcome in a notification, including pending, rate-limited, rejected, or failed results. Calls have a five-minute minimum interval and configurable timeout. Advice must be a complete, evidence-based user action or a no-action-needed response. Rejection never prevents deterministic planning.

## Storage or device command failed

Check Home Assistant disk space, storage permissions, the mapped device action, and feedback. Device dispatch times out after 30 seconds, possibly after acceptance. Failed storage writes block new acquisitions and remain pending; uncertain commands retain ownership and EV capacity reservations.

Turn off the affected control, run `ha_energy_planner.restore_safe_state`, and verify physical state. Restoration remains available with storage errors, but a subsequent save failure still needs resolution. Do not delete `.storage` to clear an ownership or reservation warning.

## Diagnostics and issue reporting

1. Record Home Assistant and Energy Planner versions and the affected named entry.
2. Inspect current state and plan evidence; request a replan if needed.
3. Run `ha_energy_planner.run_preflight`.
4. Download integration diagnostics or call `ha_energy_planner.export_support_bundle`.
5. Include relevant log excerpts and reproduction steps in an [issue](https://github.com/barneyonline/ha-energy-planner/issues).

With multiple entries, include the intended `config_entry_id` in every action. Exports and preflight return data that scripts can capture with `response_variable`; see [action examples](Safety-and-Production#home-assistant-actions).

Diagnostics and recorder-facing attributes are bounded, so detailed evidence may be compacted. Routine successful recovery is quiet; repeated actionable alerts are deduplicated. Turning fallback notifications off does not turn safety checks off.

Do not post access tokens, raw AI prompts/output, precise locations, vehicle identifiers, or private household schedules. Review redacted exports before sharing; the configured AI provider may retain its own request logs.

## Detailed recovery evidence

The [Recovery Diagnostics](Recovery-Diagnostics) guide covers startup warm-up and input warnings, source timestamps, consumption sample pairing, pending and interrupted climate restoration, delayed feedback, power reservations, notification cleanup and legacy target repairs. Use [Enphase Export Limit](Enphase-Export-Limit) for blocked requests, Unconfirmed readback and pending baseline restoration.

## Related pages

- [Installation](Installation)
- [Setup and Configuration](Hub-and-Input-Setup)
- [Safety and Production](Safety-and-Production)
- [Upgrading and Changes](Upgrading-and-Changes)
