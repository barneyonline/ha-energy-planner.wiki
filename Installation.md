<img src="images/banners/installation.svg" alt="Installation banner" width="100%">

Use this page for first install, updates, initial Planner Hub setup, HACS custom repository installation, manual copy installation, and removal.

## Contents

- [Quick start](#quick-start)
- [Requirements and compatibility](#requirements-and-compatibility)
- [Installation](#installation)
- [Initial setup](#initial-setup)
- [Updating](#updating)
- [Removing the integration](#removing-the-integration)
- [Related pages](#related-pages)

## Quick start

1. Add `https://github.com/barneyonline/ha-energy-planner` to HACS as a custom **Integration** repository, or copy `custom_components/ha_energy_planner` manually.
2. Restart Home Assistant.
3. Go to Settings -> Devices and services -> Add integration.
4. Search for **Energy Planner**.
5. Click **Submit** to create the Planner Hub.
6. Open the Energy Planner integration page.
7. Add Energy, Climate, Presence, Enphase, AI, and EV inputs from the buttons on the integration page.
8. Keep **Dry run** enabled while validating behavior.

## Requirements and compatibility

- Home Assistant `2026.6.0` or newer.
- Python `3.14+` in the development/test environment.
- Integration domain: `ha_energy_planner`.
- Integration display name: **Energy Planner**.
- Integration type: `hub`.
- IoT class: `local_polling`.
- Current release line: `0.1.x`.

Energy Planner does not authenticate directly with vendor cloud APIs. It reads existing Home Assistant entities and calls configured Home Assistant services. Vendor-specific behavior depends on the integrations already installed in your Home Assistant instance.

## Installation

### Recommended: HACS custom repository

Energy Planner is not currently in the default HACS catalog. Add it manually:

1. Open Home Assistant.
2. Go to **HACS -> Integrations**.
3. Open the three-dot menu.
4. Select **Custom repositories**.
5. Enter:

```text
https://github.com/barneyonline/ha-energy-planner
```

6. Select category **Integration**.
7. Click **Add**.
8. Search HACS for **Energy Planner**.
9. Download the latest release.
10. Restart Home Assistant.
11. Add the integration from **Settings -> Devices and services -> Add integration**.

### Alternative: Manual copy

1. Download or clone the repository.
2. Copy `custom_components/ha_energy_planner` into your Home Assistant `custom_components` directory.

```text
<homeassistant_config_dir>/
  custom_components/
    ha_energy_planner/
      __init__.py
      manifest.json
      ...
```

3. Restart Home Assistant.
4. Go to Settings -> Devices and services -> Add integration -> **Energy Planner**.
5. Click **Submit** to create the Planner Hub.

## Initial setup

The initial setup flow intentionally does not require entity inputs.

The setup dialog should say:

```text
Click Submit to create the Planner Hub. Add energy, climate, EV, and Enphase inputs from the integration page after setup.
```

After the hub exists, add inputs from the integration page:

| Button | Purpose |
| --- | --- |
| Add hub | Create or manage the Planner Hub entry. |
| Energy | Tariffs, PV forecast, baseline load forecast, battery SOC. |
| Climate | Climate entity, weather, HVAC power, automations, comfort targets. |
| Presence | Person entities used for occupancy-aware planning. |
| Enphase | System profile select entity and scenario profile names. |
| AI | Optional local AI Task advisory entity. |
| EV | EV SOC, connected state, ready-by and target helpers, start/stop controls. |

## Updating

When installed through HACS:

1. Open HACS.
2. Update Energy Planner.
3. Restart Home Assistant.
4. Open the Energy Planner integration page.
5. Review release notes for new setup fields, entities, or safety behavior.

For manual installs, replace the `custom_components/ha_energy_planner` directory and restart Home Assistant.

## Removing the integration

1. Go to Settings -> Devices and services -> Integrations.
2. Locate **Energy Planner**.
3. Delete the integration entry.
4. If installed through HACS, remove the downloaded integration from HACS.
5. Restart Home Assistant if HACS asks you to.

Removing Energy Planner does not remove the source integrations or helper entities you mapped into Energy Planner.

## Related pages

- [Hub and Input Setup](Hub-and-Input-Setup)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
