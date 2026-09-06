<img src="images/banners/home.svg" alt="Energy Planner Home Assistant banner" width="100%">

Energy Planner coordinates tariffs, solar, household load, battery reserves, EV charging, climate comfort, and Enphase profiles through existing Home Assistant entities and actions.

This wiki covers **v1.0.0**, released on **5 September 2026**, and the current setup and operating model. Upgrading from an older version? Start with [Upgrading and Changes](Upgrading-and-Changes).

## Common tasks

| Task | Start here |
| --- | --- |
| Install or remove Energy Planner | [Installation](Installation) |
| Name a planner and configure its inputs | [Setup and Configuration](Hub-and-Input-Setup) |
| Set up tariffs, solar, built-in load forecasting, battery and grid limits | [Energy Planning](Energy-Planning) |
| Configure direct EV charging, target SOC, ready-by, and daylight charging | [EV Charging](EV-Charging) |
| Configure climate, zones, presence, and manual overrides | [Climate and Presence](Climate-and-Presence) |
| Configure Enphase profiles or on-demand AI explanations | [Enphase and AI](Enphase-and-AI) |
| Review plans, enable Automatic control, pause, or restore devices | [Safety and Production](Safety-and-Production) |
| Diagnose learning, unavailable inputs, recovery, or failed commands | [Troubleshooting](Troubleshooting) |
| Review upgrade requirements and retired interfaces | [Upgrading and Changes](Upgrading-and-Changes) |
| Contribute or run validation | [Development](Development) |

## Requirements

- Home Assistant **2026.6.0 or newer**; the pinned release-validation baseline is **2026.9.0**.
- Import and export tariff forecasts, an external PV forecast, and battery SOC.
- A measured whole-home consumption sensor in W, kW, or MW, with retained Recorder history for the built-in load model.
- The device controls and feedback required by the areas you choose to manage.

Weather, carbon intensity, measured PV power, and AI are optional. Energy Planner needs no separate vendor credentials or third-party Python dependencies. AI providers can be local or remote; selected planner context is sent to the configured provider only when Explain is requested.

## Setup and operating model

Create a named planner, then open **Configure**. Each entry has one Energy Planner device containing all its controls and entities. Create one named entry per EV; actuator mappings cannot be shared between entries.

1. Map energy and device inputs and review their limits.
2. Enable **Climate control**, **EV control**, or **Enphase control** for the areas you want to evaluate.
3. Leave **Automatic control** off while reviewing **Current state**, **Next actions**, **Plan health**, and the **Plan** calendar.
4. Allow the load model to become usable and collect healthy review plans.
5. Run the safety check and resolve its blockers.
6. Turn on **Automatic control** when the plan and device behavior are understood.

**Automatic control** records your request to operate. **Armed** reports actual command authority. **Mode** distinguishes `review`, `recovery`, and `active`. An enabled Automatic control switch alone does not prove that device commands are permitted.

The Plan calendar and summaries omit areas whose device-control switch is off. Review mode generates plans without acquiring device control; restoration of previously owned devices can still occur.

<img src="images/planner-overview.png" alt="Energy Planner device page showing control switches, Armed as Running, Mode as Active, and current and next device states" width="100%">

*Example of an active installation with Climate and EV control enabled and Enphase control disabled. Screenshots in this wiki show one installation's selected entities, settings, and live state; they are not first-run defaults.*

## Home Assistant actions

The integration provides replan, preflight, diagnostic export, safe-state restoration, pause/resume, EV ready-by, manual HVAC override, and advanced arming/disarming actions. See [Safety and Production](Safety-and-Production#home-assistant-actions) for names and examples. Include `config_entry_id` whenever more than one planner is loaded.

Use stable entity states and standard Home Assistant automation building blocks. Energy Planner does not add custom automation triggers or conditions.

## Project links

- [Latest release](https://github.com/barneyonline/ha-energy-planner/releases/latest)
- [Repository and README](https://github.com/barneyonline/ha-energy-planner)
- [Changelog](https://github.com/barneyonline/ha-energy-planner/blob/main/CHANGELOG.md)
- [Issues](https://github.com/barneyonline/ha-energy-planner/issues)
- [Quality-scale evidence](https://github.com/barneyonline/ha-energy-planner/blob/main/quality_scale.yaml)
- [Requirements audit](https://github.com/barneyonline/ha-energy-planner/blob/main/docs/requirements-audit.md)

The Platinum quality label is the repository's self-assessment. Energy Planner is a custom integration; it is not reviewed, security audited, maintained, or supported by the Home Assistant project.
