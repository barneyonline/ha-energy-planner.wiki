<img src="images/banners/troubleshooting.svg" alt="Troubleshooting banner" width="100%">

Use this page to diagnose setup, confidence, preflight, dry-run, HAEO, EV, climate, Enphase, AI, and diagnostics issues.

## Contents

- [Integration cannot be installed through HACS](#integration-cannot-be-installed-through-hacs)
- [Dry-run comparison says No Dry Run](#dry-run-comparison-says-no-dry-run)
- [Confidence is 70%](#confidence-is-70)
- [Preflight reports unavailable EV buttons](#preflight-reports-unavailable-ev-buttons)
- [Production gate is not ready](#production-gate-is-not-ready)
- [HAEO fallback or HAEO service called issue](#haeo-fallback-or-haeo-service-called-issue)
- [PV forecast sensor choice](#pv-forecast-sensor-choice)
- [Weather forecast choice](#weather-forecast-choice)
- [AI advice missing or rejected](#ai-advice-missing-or-rejected)
- [Diagnostics and issue reporting](#diagnostics-and-issue-reporting)
- [Privacy](#privacy)
- [Related pages](#related-pages)

## Integration cannot be installed through HACS

Energy Planner is a HACS custom repository.

Confirm:

- repository URL is `https://github.com/barneyonline/ha-energy-planner`
- category is **Integration**
- the latest release has a valid HACS-compatible version tag
- Home Assistant was restarted after download

If HACS says a commit version cannot be used, install the latest release tag rather than an arbitrary commit.

## Dry-run comparison says No Dry Run

Dry-run comparison is created only when the planner actually runs in dry-run mode.

Check:

- `switch.system_enabled` is on
- `switch.system_dry_run` is on
- press `button.system_replan`
- wait a few seconds for the coordinator refresh
- check `sensor.system_plan_status` mode is `DRY_RUN`

If **Enabled** is off, the plan mode is `DISABLED`, and no dry-run comparison is recorded.

## Confidence is 70%

70% usually means Energy Planner found current point values but not forecast series data for at least one required forecast source.

The **System Confidence breakdown** sensor now explains:

- the formula used
- the limiting factor
- source confidence entries
- why each source received its score
- improvement actions

To improve confidence:

- Replace point-value sensors with forecast-capable entities.
- For Solcast, use **Forecast Today** rather than **Peak Forecast Today**.
- For weather, use the hourly weather entity where available.
- Add confidence metadata to template sensors if the source is reliable.
- Fix stale, unavailable, or non-numeric inputs.

## Preflight reports unavailable EV buttons

Stateless `button` and `input_button` entities can show `unknown` and still be valid. Energy Planner accepts `unknown` for buttons and only blocks if they are missing or `unavailable`.

If preflight still reports EV controls unavailable:

- update to the latest Energy Planner release
- restart Home Assistant
- verify the entity IDs in the EV reconfigure flow
- confirm the buttons exist in Developer Tools -> States

## Production gate is not ready

Common reasons:

- fewer than three healthy dry-run cycles
- EV, climate, or Enphase control toggles are off
- production control has not been armed
- a pause is active
- configured entities or services are missing

This is expected until you intentionally complete the dry-run review.

## HAEO fallback or HAEO service called issue

Energy Planner calls HAEO through `haeo.optimize` when available.

If HAEO fails:

- confirm HAEO is installed and set up
- confirm `haeo.optimize` exists in Developer Tools -> Actions
- run preflight
- check the support bundle for HAEO baseline and flexible-load status

`haeo_service_called` can appear as evidence that HAEO was invoked. It is not automatically a production blocker unless the HAEO status or plan health is unsafe.

## PV forecast sensor choice

For [BJReplay/ha-solcast-solar](https://github.com/BJReplay/ha-solcast-solar):

- use **Forecast Today**
- do not use **Peak Forecast Today**

Energy Planner needs detailed forecast points such as `detailedForecast` and `pv_estimate`, not only the peak daily value.

If you need a full rolling 24-hour horizon, create a template sensor that combines Today and Tomorrow forecast data.

## Weather forecast choice

For [bremor/bureau_of_meteorology](https://github.com/bremor/bureau_of_meteorology), choose the **Hourly** weather entity. Climate planning uses near-term outdoor temperature points, so daily weather is usually less useful.

## AI advice missing or rejected

Energy Planner supports AI Task entities only.

Check:

- an AI Task provider is installed
- the AI reconfigure flow has an AI Task entity selected
- **AI enabled** is on
- the entity can return JSON-compatible data
- the AI device shows a rejection reason and rejected detail

AI advice is advisory only. Rejected or missing AI advice does not stop deterministic planning.

## Diagnostics and issue reporting

Before opening an issue:

1. Update to the latest release.
2. Restart Home Assistant.
3. Run **Replan**.
4. Run **Run preflight**.
5. Export a support bundle.
6. Download diagnostics.

Report issues at <https://github.com/barneyonline/ha-energy-planner/issues>.

Include:

- Home Assistant version
- Energy Planner version
- which planning area is affected
- support bundle or diagnostics where relevant
- relevant Home Assistant log excerpts

## Privacy

Do not post:

- Home Assistant long-lived access tokens
- addresses or precise location
- raw AI prompts or model output
- vehicle identifiers
- household schedule details
- unredacted diagnostics containing private entity names

## Related pages

- [Installation](Installation)
- [Hub and Input Setup](Hub-and-Input-Setup)
- [Safety and Production](Safety-and-Production)
