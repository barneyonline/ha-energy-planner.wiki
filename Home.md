<img src="images/banners/home.svg" alt="Energy Planner Home Assistant banner" width="100%">

Use this wiki to install Energy Planner, map Home Assistant entities into planning areas, run safe dry-run plans, understand confidence and preflight results, and prepare for controlled production use.

> [!IMPORTANT]
> Energy Planner is in active development and is not ready for production use. Do not rely on it for real device control, billing decisions, or unattended energy automation yet.
>
> Keep **Dry run** enabled while validating the plan against your household, tariff, solar, battery, EV, and climate behavior.

## Common tasks

| Task | Start here |
| --- | --- |
| Install through HACS custom repository or manual copy | [Installation](Installation) |
| Create the Planner Hub and add planning-area inputs | [Hub and Input Setup](Hub-and-Input-Setup) |
| Configure tariffs, PV forecast, load forecast, weather, battery SOC, and HAEO | [Energy Planning](Energy-Planning) |
| Configure EV SOC, connected state, ready-by time, target SOC, and start/stop controls | [EV Charging](EV-Charging) |
| Configure climate, comfort targets, HVAC power, automations, manual override, and presence | [Climate and Presence](Climate-and-Presence) |
| Configure Enphase profiles and optional AI advice | [Enphase and AI](Enphase-and-AI) |
| Run dry-run comparisons, preflight, production arming, pause/resume, and rollback | [Safety and Production](Safety-and-Production) |
| Fix missing inputs, 70% confidence, unsafe plans, HAEO fallback, or inactive dry-run comparisons | [Troubleshooting](Troubleshooting) |
| Run tests or contribute changes | [Development](Development) |

## Release links

- [Latest release](https://github.com/barneyonline/ha-energy-planner/releases)
- [Repository](https://github.com/barneyonline/ha-energy-planner)
- [Issues](https://github.com/barneyonline/ha-energy-planner/issues)
- [Quality scale evidence](https://github.com/barneyonline/ha-energy-planner/blob/main/quality_scale.yaml)
- [Requirement evidence](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/requirements-audit.md)

## Requirements

- Home Assistant `2026.6.0` or newer.
- Energy Planner installed as a custom integration under `custom_components/ha_energy_planner`.
- Existing Home Assistant entities for the inputs you want to plan around.
- Optional but recommended companion integrations:
  - [Amber Electric core integration](https://github.com/home-assistant/core/tree/dev/homeassistant/components/amberelectric) or [hass-energy/amber-express](https://github.com/hass-energy/amber-express)
  - [BJReplay/ha-solcast-solar](https://github.com/BJReplay/ha-solcast-solar)
  - [hass-energy/hafo](https://github.com/hass-energy/hafo)
  - [bremor/bureau_of_meteorology](https://github.com/bremor/bureau_of_meteorology)
  - [hass-energy/haeo](https://github.com/hass-energy/haeo)
  - [barneyonline/ha-enphase-energy](https://github.com/barneyonline/ha-enphase-energy)
  - [jonasbkarlsson/ev_smart_charging](https://github.com/jonasbkarlsson/ev_smart_charging)
  - [kvanbiesen/bmw-cardata-ha](https://github.com/kvanbiesen/bmw-cardata-ha)
  - [jekalmin/extended_openai_conversation](https://github.com/jekalmin/extended_openai_conversation), only when it exposes an AI Task entity

## Integration model

Energy Planner creates one Planner Hub. The hub starts without required inputs, then you add planning areas from the integration page:

- **Energy**: tariff, solar forecast, baseline load forecast, battery SOC.
- **Climate**: climate entity, HVAC power, weather, automations, comfort target helpers.
- **Presence**: one or more `person` entities.
- **Enphase**: current system profile plus scenario profile names.
- **AI**: optional local AI Task advisory entity.
- **EV**: EV SOC, connected state, charging state, target SOC, ready-by helper, start/stop controls.

Each planning area appears as a Home Assistant device with relevant diagnostic entities and timelines.

## Safe operating path

1. Install Energy Planner.
2. Add the Planner Hub.
3. Add planning-area inputs.
4. Leave **Enabled** off and **Dry run** on while configuring.
5. Turn **Enabled** on only when you want the planner to create dry-run plans.
6. Keep **Dry run** on and press **Replan**.
7. Review the dry-run comparison, 24-hour device plans, confidence breakdown, AI advice, execution audit, and preflight result.
8. Run multiple healthy dry-run cycles.
9. Arm production control only after the dry-run plan matches expectations.
10. Disable **Dry run** only when ready for real device service calls.

## Main Home Assistant services

- `ha_energy_planner.replan`
- `ha_energy_planner.run_preflight`
- `ha_energy_planner.export_diagnostics`
- `ha_energy_planner.export_support_bundle`
- `ha_energy_planner.restore_safe_state`
- `ha_energy_planner.arm_production_control`
- `ha_energy_planner.disarm_production_control`
- `ha_energy_planner.pause_control`
- `ha_energy_planner.resume_control`
- `ha_energy_planner.set_ev_ready_by`
- `ha_energy_planner.set_manual_hvac_override`

## Install

- [Installation](Installation)
- [Hub and Input Setup](Hub-and-Input-Setup)

## Operate

- [Energy Planning](Energy-Planning)
- [EV Charging](EV-Charging)
- [Climate and Presence](Climate-and-Presence)
- [Enphase and AI](Enphase-and-AI)
- [Safety and Production](Safety-and-Production)

## Troubleshoot

- [Troubleshooting](Troubleshooting)

## Technical and development

- [Development](Development)
