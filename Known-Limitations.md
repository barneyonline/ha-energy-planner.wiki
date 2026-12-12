<img src="images/banners/known-limitations.png" alt="Known Limitations — Requirements, boundaries and evidence limits." width="1200">

# Known limitations

- Tariff and PV forecasts must come from other Home Assistant integrations. Energy Planner does not fetch forecasts directly.
- Under normal checks the load model needs at least three qualifying days of Recorder history and must pass coverage and holdout checks before forecast-dependent commands are allowed.
- Missing, stale, invalid, or unconfirmed inputs fail closed. This can suppress otherwise economical actions.
- Enphase Profile control is limited to the verified profiles exposed by the mapped Home Assistant integration; it does not directly command battery charge or discharge power.
- EV control requires a mapped target-SOC entity and confirmed charger feedback. Cars sharing one charger use tracked vehicle profiles.
- After the Solcast unit correction, PV calibration restarts from new forecast evidence; older models and training snapshots are discarded. Explicit W/kW/MW forecast units remain supported.
- Climate comfort holds prevent reacquisition until their expiry. An expired hold alone does not block a new preconditioning cycle.
- Reaching the preconditioning target enters pre-peak or peak coast immediately, reducing thermostat demand while retaining schedule suppression and the original restoration baseline. Heating coasts until the lower comfort boundary; cooling until the upper boundary. Comfort handoffs retain the release hold through the original tariff end. Coasting may still run the compressor.
- [Climate control](Climate-and-Presence#main-thermostat-and-zones) needs verified airflow and restorable settings. A planned window alone cannot confirm that the equipment ran.
- [AI scheduling](Enphase-and-AI#ai-setup) requires an eligible control area and a locally accepted schedule. Explain provides advice only. Either feature may send data to a remote provider.
- [Force Active](Safety-and-Production#force-active) relaxes selected checks temporarily. Required live inputs and equipment limits still apply.

## Related pages

- [Climate and Presence](Climate-and-Presence)
- [Energy Planning](Energy-Planning)
- [EV Charging](EV-Charging)
- [Enphase Export Limit](Enphase-Export-Limit)
