<img src="images/banners/installation.png" alt="Installation — Install, update and connect to Home Assistant." width="1200">

Use this page for installation, initial setup, updates, and removal. For migration from the older wiki's setup, see [Upgrading and Changes](Upgrading-and-Changes).

This guide targets **1.4.0 preparation**. Its Home Assistant minimum takes effect with 1.4.0; check the [release notes](https://github.com/barneyonline/ha-energy-planner/releases) for the published version.

## Requirements and compatibility

| Item | Supported configuration |
| --- | --- |
| Home Assistant minimum | `2026.10.0` |
| Pinned validation baseline | `2026.10.0`; CI also covers floating stable |
| Current documented release | `1.0.0` |
| Integration domain | `ha_energy_planner` |
| Integration type / IoT class | `service` / `calculated` |
| Multiple entries | Supported; use a unique planner name for each EV |

Energy Planner reads existing Home Assistant entities and calls Home Assistant actions. Install and configure the integrations that provide your tariff forecasts, PV forecast, household consumption, battery SOC, and device controls first. Recorder must retain history for the measured household-load sensor. See [Energy Planning](Energy-Planning) for source requirements.

Export-only operation needs an export-price forecast and mapped Export Limit control/readback; unrelated import, solar, consumption and battery inputs are optional. See [Enphase Export Limit](Enphase-Export-Limit).

## Install through HACS

Energy Planner uses a HACS custom repository:

1. Open **HACS**, then the three-dot menu → **Custom repositories**.
2. Enter `https://github.com/barneyonline/ha-energy-planner`.
3. Select category **Integration** and add the repository.
4. Find **Energy Planner** and download the latest release.
5. Restart Home Assistant.
6. Open **Settings → Devices & services → Add integration → Energy Planner**.

## Manual installation

1. Download the release or repository.
2. Copy `custom_components/ha_energy_planner` into your Home Assistant configuration's `custom_components` directory.
3. Restart Home Assistant.
4. Add **Energy Planner** from **Settings → Devices & services**.

The resulting directory is `<config>/custom_components/ha_energy_planner/`, containing `manifest.json`, `__init__.py`, and the other integration files.

## Initial setup

The first dialog asks only for **Planner name**. Choose a unique name, such as **Family EV**, and submit. Then open the entry's **Configure** page to map inputs and policy in six collapsible sections.

The entry has one planner device plus sibling vehicle devices for saved profiles. Open **Configure → Planner settings** for inputs and policy; **Add vehicle**, **Edit vehicle**, and **Remove vehicle** manage profiles. Source vehicle telemetry stays in its source integration.

Enable the device-control switches for the areas you want to evaluate, keep **Automatic control** off, and follow [Setup and Configuration](Hub-and-Input-Setup). Planning and model learning can then be reviewed before device control is armed.

## Updating

1. Back up Home Assistant, including integration storage, config entries, and entity/device registries. Record the installed integration version.
2. Read the [release notes](https://github.com/barneyonline/ha-energy-planner/releases) and [upgrade guide](Upgrading-and-Changes).
3. Update in HACS, or replace the integration directory for a manual installation.
4. Restart Home Assistant.
5. Confirm mappings, entity IDs, control intent, and device feedback. Review **Current state**, **Next actions**, and the safety-check result.

Previously active entries can retain Automatic control intent across restart, while recovery may keep Armed off. Configuration or model-contract changes can require fresh review evidence.

If an old EV configuration cannot migrate because its target SOC is missing, open **Settings → System → Repairs** and select the target entity. Repairs retries migration immediately and preserves settings and recovery data. Reconfigure also accepts the corrected target and directs you to Repairs. Enable disabled entries before repairing them; do not delete the entry or edit `.storage` to bypass migration.

A file-only downgrade is not a supported rollback. Restore the complete matching pre-upgrade backup and integration version with control disabled, then verify devices.

## Removing the integration

1. Turn off **Automatic control** and the individual device-control switches.
2. Run **Restore safe state** and verify EV, Enphase, thermostat, zones, and automation feedback.
3. Delete the entry from **Settings → Devices & services → Energy Planner**.
4. Remove the integration through HACS, or delete its integration directory for a manual install.
5. Restart Home Assistant if the integration files were removed.

Entry deletion removes its model and audit storage only when ownership and reservations are resolved. Uncertain recovery evidence is retained with a log message. Other entries, source integrations, mapped helpers, and the shared legacy import archive are not deleted. See [retained data](Upgrading-and-Changes#storage-and-rollback) before removing leftover storage.

## Release archives

Published releases include a component ZIP and SHA-256 checksum after version validation and a packaged runtime smoke test. Maintainers can rebuild missing assets for an existing tag using the Release Assets workflow; see the [release checklist](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/release-checklist.md).

## Related pages

- [Setup and Configuration](Hub-and-Input-Setup)
- [Safety and Production](Safety-and-Production)
- [Upgrading and Changes](Upgrading-and-Changes)
- [Troubleshooting](Troubleshooting)
