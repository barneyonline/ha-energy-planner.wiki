<img src="images/banners/development.svg" alt="Development banner" width="100%">

Use this page as a contributor map for the Energy Planner integration source layout, runtime shape, test harness, validation scripts, and safety rules.

## Contents

- [Runtime shape](#runtime-shape)
- [Repository layout](#repository-layout)
- [Test harness](#test-harness)
- [CI parity checks](#ci-parity-checks)
- [Development notes](#development-notes)
- [Related pages](#related-pages)

## Runtime shape

The integration creates one Planner Hub config entry. Planning-area subentries add Energy, Climate, Presence, Enphase, AI, and EV mappings. The coordinator builds a decision context, runs HAEO where available, creates a deterministic plan, records compact evidence, and asks the executor to evaluate due actions.

```mermaid
flowchart TD
    A["Config flow"] --> B["Planner Hub entry"]
    B --> C["Planning-area subentries"]
    C --> D["Coordinator"]
    D --> E["Input Manager"]
    E --> F["Decision Context"]
    F --> G["HAEO Adapter"]
    F --> H["Deterministic Planner"]
    G --> H
    H --> I["Constraint Validator"]
    I --> J["Store"]
    I --> K["Executor"]
    K --> L["EV adapter"]
    K --> M["Daikin adapter"]
    K --> N["Enphase adapter"]
```

## Repository layout

Integration source lives in `custom_components/ha_energy_planner/`.

Important modules:

- `config_flow.py`: setup, reconfigure, options, subentry flows, selector validation
- `coordinator.py`: refresh lifecycle, state listeners, context build, HAEO phases, persistence, AI throttling, execution handoff
- `inputs.py`: Home Assistant state normalization and confidence-source evidence
- `planner.py`: deterministic planning logic, confidence calculation, device timelines
- `constraints.py`: hard-constraint validation
- `executor.py`: active-mode gate, dry-run skip behavior, audit outcomes, rollback notifications
- `preflight.py`: non-commanding readiness checks
- `storage.py`: versioned Store persistence
- `diagnostics.py`: redacted diagnostics
- `discovery.py`: non-commanding capability discovery
- `ev_adapter.py`, `hvac_adapter.py`, `enphase_adapter.py`, `haeo_adapter.py`: service adapters
- `sensor.py`, `binary_sensor.py`, `switch.py`, `button.py`: Home Assistant entities

Tests live under `tests/`.

## Test harness

Run the full local validation gate:

```bash
HEP_SKIP_HA_SMOKE=1 scripts/docker-validate.sh
```

Run the full gate including Home Assistant smoke test:

```bash
scripts/docker-validate.sh
```

Run a targeted test file:

```bash
docker run --rm -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/work" -w /work ghcr.io/home-assistant/home-assistant:stable python3 -m pytest -q tests/test_sensor.py
```

## CI parity checks

Local validation includes:

- Python compile checks
- shell syntax checks
- quality-scale evidence validation
- pytest with 100% coverage
- replay fixtures
- live-schema fixture validation
- real-history fixture validation
- Home Assistant `check_config`
- optional Docker Home Assistant smoke test

Useful targeted commands:

```bash
docker run --rm -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/work" -w /work ghcr.io/home-assistant/home-assistant:stable python3 scripts/validate_quality_scale.py
docker run --rm -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/work" -w /work ghcr.io/home-assistant/home-assistant:stable python3 -m pytest -q
HEP_SKIP_HA_SMOKE=1 scripts/docker-validate.sh
```

## Development notes

- Keep Home Assistant I/O async.
- Do not log tokens, prompts, raw AI output, precise addresses, or unnecessary location history.
- Keep active control fail-closed.
- Preserve dry-run as the primary validation path.
- AI advice must remain advisory and schema-bounded.
- Add or update tests beside every behavior change.
- Maintain 100% coverage for changed Python modules.
- Update README, wiki, `docs/requirements-audit.md`, or `quality_scale.yaml` when behavior or evidence changes.
- Prefer existing Home Assistant entities and services over direct vendor APIs.

## Related pages

- [Hub and Input Setup](Hub-and-Input-Setup)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
