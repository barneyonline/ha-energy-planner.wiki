<img src="images/banners/development.png" alt="Development — Architecture, validation and contribution guides." width="1200">

Use this page as a contributor map for the current integration. Run the commands below from the [integration repository](https://github.com/barneyonline/ha-energy-planner), not this separate wiki checkout. Read that repository's `AGENTS.md` before making source changes.

## Runtime shape

Each named config entry owns one coordinator, a planner device plus sibling vehicle-profile devices, its entities, entry-scoped storage, and managed background work. Configure stores mappings and policy centrally. HAEO/HAFO and planning-area subentries are retired.

```mermaid
flowchart TD
    A[Named entry and Configure] --> B[Coordinator]
    B --> C[Normalized inputs and weather]
    D[Recorder history] --> E[Background load and EV training]
    E --> C
    C --> F[Deterministic EV, HVAC, and battery planning]
    C --> O[Optional scheduled AI proposal]
    O --> P[Local schedule validation]
    P --> G
    F --> G[Hard constraints and plan commit]
    G --> H[Entities, Plan calendar, diagnostics]
    G --> I[Serialized executor and runtime gates]
    I --> J[Durable recovery metadata]
    J --> K[EV, HVAC, and Enphase control]
    K --> L[Service adapters and confirmed feedback]
    M[Explain button] --> N[Bounded AI Task request]
    G --> N
    N --> H
```

Planning and device execution are decoupled so slow command feedback does not block refreshes. New plans replace stale queued work. Control transactions remain serialized, and teardown drains entry-owned work before the old coordinator loses authority.

## Source layout

All modules below are under `custom_components/ha_energy_planner/`:

| Modules | Responsibility |
| --- | --- |
| `config_flow.py`, `entry_data.py`, `subentry_migration.py`, `entity_registry_migration.py` | Named setup, combined settings, legacy migration and entity/device preservation. |
| `coordinator.py`, `startup_recovery.py`, `task_lifecycle.py`, `notifications.py` | Refresh, recovery, work lifetime, and deferred/deduplicated notifications. |
| `inputs.py`, `forecasts.py`, `weather.py` | Input normalization, source/coverage evidence, weather deadlines and cache. |
| `training.py`, `recorder_import.py`, `load_forecast.py`, `forecast_accuracy.py`, `thermal_model.py`, `ev.py` | Background history import, model training/calibration, and EV history. |
| `planner.py`, `planner_ev.py`, `planner_hvac.py`, `planner_battery.py`, `planner_confidence.py`, `planner_values.py` | Deterministic allocation, device decisions, confidence, and value comparison. |
| `constraints.py`, `preflight.py`, `discovery.py`, `safety.py` | Hard constraints, readiness, capabilities, and strict persisted safety-state parsing. |
| `executor.py`, `ev_control.py`, `hvac_control.py`, `enphase_control.py`, `command_models.py` | Serialized command/ownership transactions and execution evidence. |
| `ev_adapter.py`, `hvac_adapter.py`, `enphase_adapter.py`, `adapter_helpers.py` | Home Assistant service calls, bounded confirmation, and rollback. |
| `storage.py`, `durable_storage.py` | Versioned storage, acknowledged writes, dirty generations, cancellation and retry. |
| `ai_runtime.py`, `ai_schedule.py`, `ai_projection.py` | Scheduled AI requests, local validation and projected demand. |
| `ai_advisor.py`, `advice_runtime.py` | On-demand structured AI requests, privacy, validation, and lifetime checks. |
| `entity.py`, entity platform modules, `plan_presentation.py`, `planner_presentation.py`, `diagnostics.py` | Stable entity surfaces, calendar/summary presentation, and bounded redacted evidence. |

Tests and replay, live-schema, history, runtime, and upgrade fixtures live under `tests/`. `docs/requirements-audit.md` and `quality_scale.yaml` track implementation evidence. The pre-1.0 specification is archived in `docs/archive/` and is not the current contract.

## Validation commands

Development uses Python **3.14+** and Docker. Compatibility versions are centralized in `hacs.json` and `[tool.energy-planner.support]` in `pyproject.toml`. The full gate defaults to the pinned Home Assistant baseline rather than floating stable.

Full validation, including runtime compatibility and package smoke:

```bash
scripts/docker-validate.sh
```

Local gate without the final compatibility/package-smoke phase:

```bash
HEP_SKIP_HA_SMOKE=1 scripts/docker-validate.sh
```

Fast focused development loop:

```bash
scripts/docker-pytest-fast.sh tests/test_sensor.py
```

Pinned focused checks and quality evidence:

```bash
HEP_TEST_IMAGE="$(python3 scripts/support_policy.py image)"
docker run --rm -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/work" -w /work "$HEP_TEST_IMAGE" python3 -m pytest -q tests/test_sensor.py
docker run --rm -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/work" -w /work "$HEP_TEST_IMAGE" python3 scripts/validate_quality_scale.py
scripts/docker-mypy.sh
```

The full gate includes compilation, Ruff, strict mypy, shell syntax, export-tool dry runs, quality evidence, pytest, replay/schema/history validation, Home Assistant `check_config`, real-runtime compatibility checks, and installation smoke from the built ZIP. It records image and tool versions.

Coverage must be **100% of executable statements**. Branch coverage is measured separately, with per-module uncovered-branch limits in `tests/branch-coverage-baseline.json`; new modules have no gap allowance. Do not describe this as 100% branch coverage or increase limits simply to pass a change.

Pull-request CI selects checks from changed paths using `scripts/select_ci_checks.py`; pushes and manual runs retain broader coverage. Weekly runtime checks also detect upstream Home Assistant changes. Source behavior changes still require the repository's full validation gate.

## Safety contracts to preserve

- Confirm durable recovery metadata before acquiring a device. Failed writes remain retryable and cannot grant command authority.
- A service acceptance or timeout is not proven device state. Keep uncertain ownership and EV grid reservations until confirmed reconciliation.
- Preserve operator intent separately from effective Armed authority. Stop/restore paths remain available when ordinary starts are blocked.
- Preserve user thermostat/zone changes when they supersede saved rollback targets.
- Keep shared multi-EV reservations atomic and conservative across failed commands, reloads, and restarts.
- Publish background model and AI results only for the current configuration and coordinator lifetime.
- Keep Home Assistant I/O asynchronous and evidence bounded; exclude secrets, raw AI content, and unnecessary location history.
- Use meaningful failure, cancellation, concurrent-control, reconstructed-runtime, and decision-replay tests for changed behavior.

## Stable releases and interfaces

Within 1.x, live entity unique IDs, service names, and valid service fields/results are compatibility contracts. `review`, `recovery`, and `active` are stable Mode values. Diagnostic attributes, Store internals, generated summaries, and calendar text are not stable automation APIs.

Release preparation must use the current [release checklist](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/release-checklist.md). It requires the full automated gate, exact-revision operating evidence for stable publication, deterministic ZIP/checksum validation, package smoke, and review of required GitHub checks. Synthetic tests alone do not substitute for observed device cycles.

See [stable contracts](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/stable-release.md) for supported upgrades and storage/removal policy.

## Wiki banners

The wiki uses the approved **Planning Hub** artwork: a cyan glass planning calendar,
connected energy symbols and a ceramic solar home. All 18 guides have individual
1200 × 400 PNG banners. The README has light and dark variants of the same design.
The canonical integration icon in `images/brand/energy-planner.svg` is unchanged.

The shared artwork is in `images/artwork/planning-hub-dark.png`; editable titles
and the renderer are in `scripts/generate-doc-banners.cjs`. From this wiki checkout:

```bash
npm install --prefix /tmp/energy-planner-banner-tools --no-save --no-package-lock sharp@0.35.5
NODE_PATH=/tmp/energy-planner-banner-tools/node_modules node scripts/generate-doc-banners.cjs
```

Regenerate the whole set and inspect the images before committing. The renderer
checks text widths and preserves existing headings, anchors and guide content.
The wiki is a separate Git repository and needs its own commit and push.
`images/social-preview-planning-hub.png` is the 1280 × 640 social artwork;
GitHub's repository social preview must be uploaded separately in Settings.

## Documentation and release evidence

The README is a short overview and installation entry point. Detailed operator guidance lives in this wiki. Source-controlled decision policies, stable contracts, requirements evidence and the release checklist remain in `docs/`. Docker runners install pinned tools from `tests/requirements.txt`, including when the Home Assistant image omits pytest. Run the full gate without skip flags for release acceptance. See [architecture review](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/architecture-review-2026-09-05.md) and [quality-scale evidence](https://github.com/barneyonline/ha-energy-planner/blob/main/quality_scale.yaml).

## Related pages

- [Setup and Configuration](Hub-and-Input-Setup)
- [Safety and Production](Safety-and-Production)
- [Upgrading and Changes](Upgrading-and-Changes)
- [Troubleshooting](Troubleshooting)
