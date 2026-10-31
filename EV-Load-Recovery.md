<img src="images/banners/ev-load-recovery.png" alt="EV Load Recovery — Charging through bounded consumption outages." width="1200">

# EV charging during consumption outages

A quality-approved load model can bridge a known household-consumption outage for the
configured grace period (360 minutes / six hours by default, configurable up to 1440 minutes / 24 hours; zero disables fallback). On upgrade, earlier positive settings below six hours are raised to six hours once. Subsequent explicit choices are preserved. Numeric readings with stale source timestamps use the same bounded fallback; publishing the same old sample does not refresh its age.
During that period, the planner adds **1 kW** to the model's conservative upper household
load estimate. An existing EV session may continue despite economic scheduling changes,
but its charging power cannot increase above the observed current-limit setting (or the
configured fixed rate). Insufficient conservative capacity causes a reduction where the
normal confirmed-current path permits it, or a safety pause. Other EV reservations,
vehicle identity, target SOC, charger capability, user price ceilings and safety checks
remain enforced. Forecast headroom is an estimate, not electrical overload protection.

Scheduled automatic sessions may start during fallback only when the normal vehicle, tariff and readiness checks pass and conservative capacity is sufficient. They retain the observed current-limit ceiling; uncertain recovery must stabilize before a new start. The
`ha_energy_planner.charge_now` action accepts `duration_minutes` from 1
through 240. It bypasses economic timing and price ceilings, but retains capacity,
connection, target SOC and charger checks. Each request waits for a fresh input assessment; a failed refresh prevents the start.
Failed requests explain the blocking reason.
The `ha_energy_planner.cancel_charge_now` action confirms a stop and holds charging off for one hour. The override
expires using an execution timer; an earlier load-fallback deadline still wins. Reload
recovery retains the existing conservative ownership and reservation handling.

After the grace expires, automatic charging pauses: the forecast does not authorize
indefinite operation without live consumption. Full recovery requires two advancing source samples at least 60 seconds apart.
The first sample can be retained for a 30-minute pairing window; only the newest must
meet **Consumption recovery sample age**, configurable from 1–30 minutes under
**Planner settings → Energy, battery, grid, and data** (default 15 for cloud sources;
use 10 for faster sources).

One fresh sample observed without another failure for 90 seconds establishes limited
recovery. It retains the model's upper-load margin and original outage deadline. Existing
eligible outage continuations retain their allowance while the return stabilizes; a new
Charge now request during stabilization waits for the 90-second check. Repeated reports
of the same sample never establish full recovery. Missing/invalid/future samples, flapping
and expired budgets cannot renew the allowance or bypass the remaining device and capacity checks.
If the outage start is unknown or the model is ineligible, one sample cannot grant
forecast-only capacity authority. Full sample recovery is still available in that case.

A committed healthy plan after full sensor recovery wakes startup validation immediately.
Failed or superseded refreshes retain this handoff until a healthy plan commits.
One complete fresh safety validation replaces the extra three timed checks, followed by
normal restoration, preflight and activation verification. Disabled controls stay disabled;
climate and battery actions retain their own capability and confidence gates.

The **EV charging status** sensor shows degraded operation, recovery, and any Charge now
expiry. Load-forecast attributes expose `uncertainty_margin_kw`, `recovery_pending` and
`cost_estimates_degraded`. Actual safety/unsolicited-start stops produce a deduplicated
notification directing you to these diagnostics and the explicit Charge now control.
A confirmed charging restart clears the alert so a later interruption can notify again.
Disabling EV control or selecting review/disabled planning also clears obsolete interruption and
feasibility alerts. Confirmed unplugging retires session alerts, and a completed charge target
clears an obsolete interruption warning. Feasibility warnings follow the latest plan, including changes between an
action-limit blocker and a physical shortfall, without waiting for another device command.

Safe-state restore warnings clear after the affected device's restoration is confirmed, including
ordinary EV stops and climate releases. A full successful restore clears earlier device-specific
warnings as well. Pending Export Limit readback, skipped vehicle-session guards, and unresolved
power-limit baselines keep their warnings. Combined warnings retain the unresolved device areas
across reloads and clear only when all of those areas recover. Failed notification updates or
dismissals retry on planner refresh, including after a reload; these retries send no device
commands. Removing an entry clears its
notifications after recovery obligations are resolved; another planner's alerts remain separate.
Explicit Explain and safety-check reports remain available until dismissed or replaced. New
reports supersede older queued startup reports.

## Related pages

- [Energy Planning](Energy-Planning)
- [EV Charging](EV-Charging)
- [Recovery Diagnostics](Recovery-Diagnostics)
