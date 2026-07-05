<img src="images/banners/energy-planning.svg" alt="Energy Planning banner" width="100%">

Use this page to configure tariff, forecast, weather, battery, HAEO, cost, and confidence inputs.

## Contents

- [Setup](#setup)
- [Input fields](#input-fields)
- [Forecast confidence](#forecast-confidence)
- [HAEO optimization](#haeo-optimization)
- [Estimated daily cost](#estimated-daily-cost)
- [Recommended source integrations](#recommended-source-integrations)
- [Related pages](#related-pages)

## Setup

1. Open the Energy Planner integration page.
2. Choose **Energy**.
3. Select import and export tariff sensors.
4. Select PV forecast and baseline load forecast sensors.
5. Select battery SOC.
6. Submit the form.
7. Press **Replan** after setup.

## Input fields

| Field | Expected input | Notes |
| --- | --- | --- |
| Amber import price sensor | Price sensor in `$ / kWh`, `AUD/kWh`, `c/kWh`, or compatible attributes | Can include forecast attributes. |
| Amber export price sensor | Feed-in price sensor in compatible units | Can include forecast attributes. |
| PV forecast sensor | Power or energy forecast sensor | For Solcast, choose **Forecast Today**, not **Peak Forecast Today**. |
| Baseline load forecast sensor | Household load forecast in W, kW, or MW | HAFO or template sensors are typical. |
| Battery SOC sensor | Percentage sensor | Used for reserve and safety constraints. |

## Forecast confidence

The confidence sensor uses this formula:

```text
overall = min(input_health_score, forecast_source_confidence)
```

Energy Planner records source-level evidence for required forecast inputs.

| Source shape | Confidence behavior |
| --- | --- |
| Forecast series with no confidence metadata | Treated as 100% source confidence. |
| Forecast series with `confidence`, `confidence_percent`, `forecast_confidence`, or `forecast_confidence_percent` | Uses the metadata value. |
| Current point value only | Treated as 70% because the value must be repeated across the planning horizon. |
| Invalid or non-numeric value | Treated as unsafe or 0% confidence, depending on the field. |

To raise confidence:

- Use forecast-capable entities rather than point-in-time sensors.
- Add confidence metadata to template sensors where appropriate.
- Fix stale, unavailable, or non-numeric source entities.
- Prefer forecast sensors with enough points to cover the configured planning horizon.

## HAEO optimization

Energy Planner can call HAEO through the response-capable service:

```yaml
service: haeo.optimize
```

The planner uses HAEO in two phases:

1. **Baseline solve** for grid and battery context.
2. **Flexible-load solve** after projecting EV and HVAC demand.

If HAEO fails or returns unhealthy data, Energy Planner records fallback status and keeps deterministic constraints in place.

## Estimated daily cost

The estimated daily cost sensor combines:

- import tariff
- export tariff
- baseline household load
- PV forecast
- projected EV charging load
- projected HVAC preconditioning/suppression load where relevant

The value is a planning estimate. It is not a billing-grade total and should not be used as a settlement number.

## Recommended source integrations

- Amber prices: [Home Assistant Amber Electric](https://github.com/home-assistant/core/tree/dev/homeassistant/components/amberelectric) or [hass-energy/amber-express](https://github.com/hass-energy/amber-express)
- PV forecast: [BJReplay/ha-solcast-solar](https://github.com/BJReplay/ha-solcast-solar), [hass-energy/hafo](https://github.com/hass-energy/hafo), or equivalent
- Baseline load: [hass-energy/hafo](https://github.com/hass-energy/hafo) or equivalent
- Weather: [bremor/bureau_of_meteorology](https://github.com/bremor/bureau_of_meteorology) or equivalent
- HAEO: [hass-energy/haeo](https://github.com/hass-energy/haeo)

## Related pages

- [Hub and Input Setup](Hub-and-Input-Setup)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
