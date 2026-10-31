<img src="images/banners/upgrading-and-changes.png" alt="Upgrading and Changes — Release changes and migration guidance." width="1200">

The previous wiki revision covered **v1.0.0**. These guides now include the operator detail moved from the README for **v1.4.0 preparation**, based on main commit [`8916078`](https://github.com/barneyonline/ha-energy-planner/commit/8916078). Publication is tracked in [Releases](https://github.com/barneyonline/ha-energy-planner/releases).

The guides describe current behavior. The table below explains the significant transitions; intermediate features that were subsequently retired are not current setup instructions.

## What changed

| Release period | Change that matters when upgrading | Current guide |
| --- | --- | --- |
| 0.2–0.5, July | Marginal-value planning, battery capacity/efficiency/power modelling, priorities, per-area confidence, measured forecast calibration, optional carbon, stricter continuous coverage, and a second PV input. Default horizon became 12 hours. | [Energy Planning](Energy-Planning) |
| 0.6–0.8, July–August | Direct EV scheduling/control replaced the dependency on EV Smart Charging. Named entries, feedback confirmation, shared household EV capacity reservations, persistent ownership, and transactional restoration were added. | [EV Charging](EV-Charging) |
| 0.8.5–0.9.0, August | Climate gained precondition/coast/release lifecycles and zone restoration. The UI moved to one device per entry, Configure, Automatic control, combined summaries, and a Plan calendar. AI became on-demand Explain. | [Setup and Configuration](Hub-and-Input-Setup), [Climate and Presence](Climate-and-Presence), [Enphase and AI](Enphase-and-AI) |
| 0.9.1–0.9.4, August | Built-in Recorder-trained load forecasting replaced external load forecasts; HAEO/HAFO were removed. Three qualifying training days and conservative validation gates became current. Individual device-control switches and six grouped settings sections were introduced. | [Energy Planning](Energy-Planning), [Safety and Production](Safety-and-Production) |
| 0.9.5–0.9.12, August | Redundant EV/pause controls were removed. Complete EV charging-window events, explicit Explain/safety-check notifications, scheduler guard pairing, away preconditioning, scoped safety gates, and startup recovery were refined. | [EV Charging](EV-Charging), [Climate and Presence](Climate-and-Presence), [Safety and Production](Safety-and-Production) |
| 0.9.13–0.9.16, August | The vehicle's live target SOC became authoritative; fallback/minimum/maximum EV SOC settings were removed. Charge-rate learning, main-first zone synchronization, bounded load-outage grace, hourly weather retrieval, and more reliable restoration/recovery followed. | [EV Charging](EV-Charging), [Climate and Presence](Climate-and-Presence), [Troubleshooting](Troubleshooting) |
| 0.9.17–0.9.18, August–September | Opt-in lowest-cost daylight charging, Mode recovery state, new diagnostics, strict typing, and automatic compensation for charger-initiated plug-in charging. | [EV Charging](EV-Charging), [Setup and Configuration](Hub-and-Input-Setup), [Development](Development) |
| 1.0.0, September | Durable storage is required before new device acquisition; disarming still restores HVAC when storage fails. Whole-window EV cost comparison, first-use AI Task support, old-EV migration repair, command/weather deadlines, background training/lifetime safeguards, resolved-storage cleanup, and stable interface/release validation contracts. | [Safety and Production](Safety-and-Production), [Enphase and AI](Enphase-and-AI), [Development](Development) |

Since v1.0: tracked vehicle profiles, persistent confirmed calendar history, configurable action allowances, guarded load-outage recovery, independent Export Limit control, delayed Daikin feedback reconciliation, scheduler guard leases and per-zone temperature/adaptive learning are documented in their current guides.

**v1.4.0 requires Home Assistant 2026.10.0 or newer.** Upgrade Home Assistant first, back up configuration and integration storage, then review control intent and device feedback after restarting. Legacy missing-target Repairs now retry migration directly; restart-only compatibility paths are removed. Confirmed Export Limit baseline restorations now appear once in calendar history; older omitted restorations cannot be reconstructed.

See the [complete changelog](https://github.com/barneyonline/ha-energy-planner/blob/main/CHANGELOG.md).

## Replace old setup instructions

| Older wiki/interface | Current replacement |
| --- | --- |
| Planner Hub plus Energy/Climate/Presence/Enphase/AI/EV subentries and devices | One planner device plus sibling vehicle-profile devices; Planner settings and vehicle options under Configure. Existing mappings migrate. |
| Enabled and Dry run switches | Review with Automatic control off; enable selected device-control switches, then use guarded Automatic control. |
| Production readiness / Dry-run comparison / per-area plan and state sensors | Armed, Mode, Current state, Next actions, Plan calendar, diagnostics, and safety-check response. |
| External baseline-load forecast, HAFO, HAEO, `haeo.optimize` | Measured gross household power plus Recorder-trained built-in forecasting and deterministic planning. |
| Template combining Solcast Today/Tomorrow solely for horizon coverage | Map Forecast Today and Second PV forecast / Forecast Tomorrow directly. |
| EV Smart Charging scheduling dependency | Native charging policy and direct charger controls. |
| Fallback Target SOC, Minimum/Maximum EV SOC, native Target SOC entity, `set_ev_target_soc` | Required live Vehicle target SOC mapping. Change the target at its source. |
| Native Ready by, opportunistic controls, duplicate Keep charger on switch | EV charging settings; `set_ev_ready_by` remains available. |
| Manual EV Start/Stop charging and one-hour/four-hour pause buttons | Current control switches, safe-state restoration, and bounded pause/resume actions. |
| Precondition configured zones only | Synchronise configured zone temperatures; main target is always set and confirmed first. |
| AI enabled and background advice | Optional AI Task mapping and on-demand Explain. |

Older entity registry entries may be intentionally removed; update dashboards and automations to use the current surfaces. Use actual entity IDs from your entry, not old `system_*` examples.

## Upgrade checklist

1. Back up Home Assistant config entries, entity/device registries, and integration storage, together with the installed integration version.
2. Prefer upgrading from **0.9.18 or newer**, the previous-release runtime fixture baseline. Older migration helpers remain supported, but not every historical release has a full runtime baseline.
3. Install the release and restart Home Assistant.
4. For pre-0.9.13 EV entries missing a vehicle target mapping, open **Settings → System → Repairs** and select **Vehicle target SOC**. Migration retries immediately without losing ownership/settings. Reconfigure also accepts the target and directs you to Repairs; enable disabled entries first.
5. Open **Configure** and check measured household-load mapping, live EV target, actuator mappings, battery/grid limits, zone synchronization, and any scheduler guard pair.
6. Verify retained entity IDs, control intent, manual overrides, and physical feedback. Update references to retired entities.
7. Review the first plan and safety-check response. Model or configuration changes can renew review requirements; recovery may retain Automatic control while Armed is off.

## Storage and rollback

The Store envelope remains version 1; migrated execution history is consolidated under `execution_audit` instead of a duplicate `outcomes` list. Storage details are not a public automation interface.

Failed saves block new acquisitions and remain pending for retry. Existing ownership still needs restoration. Correct disk space/permissions and confirm physical state rather than deleting recovery evidence.

A file-only downgrade is unsupported. Restore the complete matching pre-upgrade backup and integration version with control disabled, then verify devices. A backup cannot undo a command already accepted by hardware.

Deletion cleans resolved per-entry model/audit storage. Uncertain or malformed recovery state is retained with a log message; other entries and the shared legacy import archive remain. Remove retained orphan storage manually only after a complete backup and confirmation that its devices no longer need restoration.

## Stable 1.x interfaces

Live entity unique IDs and service names are compatibility contracts within 1.x. Existing valid service fields/results remain compatible; removing behavior requires a documented replacement and deprecation path before the next major version.

Automate **Mode** values (`review`, `recovery`, `active`), control intent, and Armed authority. Generated English summaries, calendar text, diagnostic attributes, timings, and Store internals can change.

## Review sources

This refresh maps the detailed README at main commit `8916078` into the existing wiki, updates conflicting v1.0 instructions, and includes the pending 1.4.0 changelog. Action examples are checked against the current service definitions. Source policies and validation evidence remain linked below.

- [Reviewed README](https://github.com/barneyonline/ha-energy-planner/blob/main/README.md)
- [Stable setup, upgrade, and interface contracts](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/stable-release.md)
- [Configuration flow](https://github.com/barneyonline/ha-energy-planner/blob/main/custom_components/ha_energy_planner/config_flow.py)
- [Entity and field labels](https://github.com/barneyonline/ha-energy-planner/blob/main/custom_components/ha_energy_planner/strings.json)
- [Home Assistant actions](https://github.com/barneyonline/ha-energy-planner/blob/main/custom_components/ha_energy_planner/services.yaml)
- [Release checklist](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/release-checklist.md)

## Related pages

- [Home](Home)
- [Installation](Installation)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
