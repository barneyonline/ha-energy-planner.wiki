<img src="images/banners/home.png" alt="Energy Planner — Smart energy planning for Home Assistant" width="1200">

Energy Planner coordinates tariffs, solar, household load, battery reserves, EV charging, climate comfort, Enphase profiles and Export Limit through existing Home Assistant entities and actions.

These guides are refreshed for **v1.4.0 preparation** on **18 October 2026**. The release raises the minimum to **Home Assistant 2026.10.0**; check [Releases](https://github.com/barneyonline/ha-energy-planner/releases) for publication status. Upgrading from an older version? Start with [Upgrading and Changes](Upgrading-and-Changes).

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
| Share one charger between cars | [Vehicle Profiles](EV-Vehicles) |
| Manage negative export tariffs | [Enphase Export Limit](Enphase-Export-Limit) |
| Review retained confirmed activity | [Plan Calendar](Plan-Calendar) |
| Understand action caps and resume climate planning | [Action Allowances](Action-Allowances) |
| Review current limitations | [Known Limitations](Known-Limitations) |
| Contribute or run validation | [Development](Development) |

## Requirements

- Home Assistant **2026.10.0 or newer**; the pinned release-validation baseline is **2026.10.0**.
- Import and export tariff forecasts, an external PV forecast, and battery SOC.
- A measured whole-home consumption sensor in W, kW, or MW, with retained Recorder history for the built-in load model.
- The device controls and feedback required by the areas you choose to manage.

Weather, carbon intensity, measured PV power, and AI are optional. Energy Planner needs no separate vendor credentials or third-party Python dependencies. AI providers can be local or remote; selected planner context is sent to the configured provider only when Explain is requested.

For export-only use, the [Export Limit guide](Enphase-Export-Limit) describes the narrower tariff/control/readback requirements; unrelated energy and climate inputs are optional.

## Setup and operating model

Create a named planner, then open **Configure**. Each entry has a planner device and sibling devices for saved vehicle profiles. Use one planner with profiles for cars sharing a charger; separate chargers use separate entries. Actuator mappings cannot be shared between entries.

1. Map energy and device inputs and review their limits.
2. Enable **Climate control**, **EV control**, or **Enphase Profile control** for the areas you want to evaluate.
3. Leave **Automatic control** off while reviewing **Current state**, **Next actions**, **Plan health**, and the **Plan** calendar.
4. Allow the load model to become usable and collect healthy review plans.
5. Run the safety check and resolve its blockers.
6. Turn on **Automatic control** when the plan and device behavior are understood.

**Automatic control** records your request to operate. **Armed** reports actual command authority. **Mode** distinguishes `review`, `recovery`, and `active`. An enabled Automatic control switch alone does not prove that device commands are permitted.

Upcoming plan windows and summaries omit disabled areas; confirmed [calendar history](Plan-Calendar) remains available. Review mode generates plans without acquiring device control; restoration of previously owned devices can still occur.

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
