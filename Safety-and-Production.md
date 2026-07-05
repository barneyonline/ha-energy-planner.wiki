<img src="images/banners/safety-and-production.svg" alt="Safety and Production banner" width="100%">

Use this page to operate Energy Planner safely: dry-run, preflight, production gate, production arming, pause/resume, support bundles, and rollback.

## Contents

- [Safety defaults](#safety-defaults)
- [Dry-run workflow](#dry-run-workflow)
- [Preflight](#preflight)
- [Production gate](#production-gate)
- [Active control](#active-control)
- [Pause and resume](#pause-and-resume)
- [Rollback](#rollback)
- [Support bundle](#support-bundle)
- [Related pages](#related-pages)

## Safety defaults

Energy Planner starts fail-closed:

- **Enabled** is off by default.
- **Dry run** is on by default.
- Device-specific active controls are off by default.
- Production control is not armed by default.
- Unsafe, stale, missing, or invalid required inputs block active control.
- AI advice is optional and advisory only.

## Dry-run workflow

Dry-run is the main validation path.

1. Turn **System Enabled** on.
2. Leave **System Dry run** on.
3. Press **System Replan**.
4. Review **System Dry-run comparison**.
5. Review the Climate, Enphase, and EV 24-hour plan sensors.
6. Review **System Confidence breakdown**.
7. Repeat through several household conditions.

Equivalent service call:

```yaml
service: ha_energy_planner.replan
```

Dry-run generates candidate actions and timelines but the executor records them as dry-run and does not send device commands.

## Preflight

Run preflight before active control:

```yaml
service: ha_energy_planner.run_preflight
```

Or press **Run preflight** on the System device.

Preflight checks:

- safe first-run mode
- configured entities present and available
- configured services registered
- recorder availability
- production gate readiness
- production control arming
- non-commanding capability discovery for HAEO, EV, HVAC, Enphase, and AI

## Production gate

Production gate readiness requires:

- no blocking preflight failures
- healthy dry-run cycles
- device controls explicitly enabled
- production control explicitly armed

The production readiness sensor shows:

- armed state
- dry-run ready cycle count
- last dry-run ready timestamp
- device control toggles
- pause state

## Active control

Active device commands require all of these:

1. Planner enabled.
2. Dry run disabled.
3. Inputs healthy enough for the action.
4. Device class control enabled.
5. Production control armed.
6. No active pause for the relevant asset.
7. Action still passes hard constraints immediately before execution.

Disable dry-run only after you understand the current plan, the preflight result, and the rollback path.

## Pause and resume

Pause all control:

```yaml
service: ha_energy_planner.pause_control
data:
  duration_minutes: 60
  asset: all
  reason: user_pause
```

Pause only one asset class:

```yaml
service: ha_energy_planner.pause_control
data:
  duration_minutes: 240
  asset: ev
  reason: user_pause_ev
```

Resume:

```yaml
service: ha_energy_planner.resume_control
data:
  reason: user_resume
```

## Rollback

If anything looks wrong:

1. Press **Restore safe state** or call `ha_energy_planner.restore_safe_state`.
2. Turn **Enabled** off.
3. Turn **Dry run** on.
4. Manually verify EV charging, Enphase profile, and climate automation state.
5. Export a support bundle.
6. Leave active control disabled until the cause is understood.

```yaml
service: ha_energy_planner.restore_safe_state
data:
  reason: user_restore
```

## Support bundle

Export a support bundle before reporting issues or enabling production:

```yaml
service: ha_energy_planner.export_support_bundle
```

The bundle contains preflight and redacted diagnostics, including compact plan, HAEO, AI, confidence, ownership, and audit state.

## Related pages

- [Hub and Input Setup](Hub-and-Input-Setup)
- [Troubleshooting](Troubleshooting)
- [Development](Development)
