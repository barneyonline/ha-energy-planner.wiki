<img src="images/banners/ev-charging.svg" alt="EV Charging banner" width="100%">

Use this page to configure EV charging inputs, ready-by planning, target SOC, start/stop controls, and 24-hour EV plan visibility.

## Contents

- [Setup](#setup)
- [Input fields](#input-fields)
- [Charging plan](#charging-plan)
- [Ready-by and target SOC helpers](#ready-by-and-target-soc-helpers)
- [Start and stop controls](#start-and-stop-controls)
- [Trip history](#trip-history)
- [Related pages](#related-pages)

## Setup

1. Open the Energy Planner integration page.
2. Choose **EV**.
3. Select the EV SOC entity.
4. Optionally select connected and charging state entities.
5. Select start and stop controls for EV Smart Charging.
6. Optionally select target SOC and ready-by helpers.
7. Press **Replan** after setup.

## Input fields

| Field | Expected input | Notes |
| --- | --- | --- |
| EV SOC sensor | Battery percentage sensor | Required for EV charging plans. |
| EV charging state entity | Binary sensor, switch, sensor, or equivalent state | Used to show current charging state. |
| EV connected entity | Binary sensor, sensor, or equivalent state | Used to avoid planning charging when disconnected. |
| EV Smart Charging start control | Switch, button, input boolean, or input button | Buttons can validly show `unknown`; Energy Planner treats them as callable unless unavailable. |
| EV Smart Charging stop control | Switch, button, input boolean, or input button | Same behavior as start control. |
| EV target SOC helper | Number, input number, select, input select, or read-only battery percentage sensor | Read-only sensors validate the current target only. |
| EV ready-by helper | Time, input datetime, input text, select, or input select | Used to set or read ready-by time. |

## Charging plan

The EV device exposes:

- **EV charging plan**
- **EV current state**
- **EV next state**
- **EV current charge state**
- **EV next charge state**

The charging plan attributes include:

- plan id
- mode
- health
- horizon hours
- interval minutes
- estimated energy in kWh
- current state
- next planned state
- planned action count
- planned actions
- timeline segments for the next 24 hours

## Ready-by and target SOC helpers

Energy Planner can use:

- a configured default ready-by time from Planner policy
- a runtime override through `ha_energy_planner.set_ev_ready_by`
- a ready-by helper entity
- a target SOC helper or sensor

Example service call:

```yaml
service: ha_energy_planner.set_ev_ready_by
data:
  ready_by: "07:30"
```

Use writable helpers if Energy Planner should update the value. Sensors are read-only and can only validate the current state.

## Start and stop controls

Use separate start and stop controls when your EV Smart Charging integration exposes them.

Supported domains:

- `switch`
- `button`
- `input_boolean`
- `input_button`

For stateless buttons, Home Assistant may show `unknown`. That is expected for buttons and does not mean the button cannot be pressed.

## Trip history

Energy Planner can summarize local trip history from EV connection and SOC changes. When enough history exists, it uses observed daily SOC consumption to calculate more realistic target SOC needs.

Until enough history exists, the planner uses fallback target SOC settings.

## Related pages

- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
