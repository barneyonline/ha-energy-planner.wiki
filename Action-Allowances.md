<img src="images/banners/action-allowances.png" alt="Action Allowances — Rolling limits and resuming climate planning." width="1200">

# Action allowances and resuming climate planning

Action limits apply over a rolling 24-hour window. Applied and dispatched failed device attempts count; locally rejected EV commands do not count; no-change outcomes and climate restoration do not. Stopping an automation that is enabled or still running counts, while repeating suppression on an idle, already-disabled automation does not. A compact persisted attempt ledger retains allowance usage even when the presentation audit rotates. Diagnostics expose each asset's limit, used and remaining actions, next expiry, and when allowance becomes available after exhaustion. Zero means unlimited. Existing installations migrate the retained audit evidence on reload.

Changing action limits, the manual climate hold duration, notification policy, or supported EV scheduling policies requests a fresh plan while preserving armed state and owned climate settings. Device mappings and other safety-sensitive changes still use the normal recovery lifecycle. Changing the default hold duration does not shorten an existing hold.

Call `ha_energy_planner.resume_climate_planning` with an optional `config_entry_id` to clear both the manual helper and internal manual climate holds. The action replans and returns current climate status when response data is requested. It retains action limits, control switches, production readiness, and input-health checks. If an action cap blocks climate startup, the climate status explains usage, the next allowance time, and the **Advanced settings → Safety and troubleshooting** setting to review. Resuming makes planning eligible again; it does not force a climate command when another gate blocks execution.

Resume climate planning bypasses refresh debounce and waits for fresh planning and queued plan execution before reporting its result. If refresh fails, it reports an error instead of returning the previous plan status; manual holds remain cleared. An old action-cap rejection is shown as previous evidence once allowance has become available. Confirmed off-state climate coasting retains its phase start in the calendar; legacy ownership without a confirmed timestamp keeps planned timing. EV safety-stop retry protection continues to use its full failure evidence separately from ordinary action allowance counts.

## Related pages

- [Safety and Production](Safety-and-Production)
- [Climate and Presence](Climate-and-Presence)
- [Plan Calendar](Plan-Calendar)
