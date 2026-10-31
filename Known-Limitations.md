<img src="images/banners/known-limitations.png" alt="Known Limitations — Requirements, boundaries and evidence limits." width="1200">

# Known limitations

- Tariff and PV forecasts must come from other Home Assistant integrations. Energy Planner does not fetch forecasts directly.
- The load model needs at least three qualifying days of Recorder history and must pass coverage and holdout checks before forecast-dependent commands are allowed.
- Missing, stale, invalid, or unconfirmed inputs fail closed. This can suppress otherwise economical actions.
- Enphase Profile control is limited to the verified profiles exposed by the mapped Home Assistant integration; it does not directly command battery charge or discharge power.
- EV control requires a mapped target-SOC entity and confirmed charger feedback. Cars sharing one charger use tracked vehicle profiles.
- After the Solcast unit correction, PV calibration restarts from new forecast evidence; older models and training snapshots are discarded. Explicit W/kW/MW forecast units remain supported.
- Climate comfort holds prevent reacquisition until their expiry. An expired hold alone does not block a new preconditioning cycle.
- Reaching the preconditioning target enters pre-peak or peak coast immediately, reducing thermostat demand while retaining schedule suppression and the original restoration baseline. Heating coasts until the lower comfort boundary; cooling until the upper boundary. Comfort handoffs retain the release hold through the original tariff end. Coasting may still run the compressor.
- Climate takeover requires enough mapped state to restore the thermostat, configured zones, and automations safely. Off zones that expose no temperature target are left out of temperature synchronisation for that takeover; the main thermostat, zone switches, and zones with valid targets remain eligible. During a planner turn-on, a deferred zone may recover its target even when Daikin publishes a fresh context: the event must have no user or parent context, match the configured main startup or an unambiguous zone actuator, and restore a finite target compatible with the active transaction and current bounds. During main-unit turn-on, the remembered mode may differ from the requested mode; zone-switch feedback must match the command-time head mode, or the requested mode when the head is off. Deferred zones may then follow the explicit main-unit mode command during its service/confirmation window, with no user or unrelated parent attribution, no auxiliary-setting changes, and only compatible recovered targets within the bounded command settling period. Unrelated manual changes remain protected. A later takeover can synchronise a recovered zone.
- Optional AI explanations depend on a configured Home Assistant `ai_task`
  entity and remain advisory only. A newly created AI Task with state `unknown`
  can be used immediately; only a missing or explicitly `unavailable` provider
  blocks Explain. A configured provider may run locally or in a cloud service;
  selected planner context is sent to that provider when Explain is requested.
- Bypassing safety gates is an advanced, default-off setting that reduces protection and should be used only with an explicit understanding of the risk.

## Related pages

- [Climate and Presence](Climate-and-Presence)
- [Energy Planning](Energy-Planning)
- [EV Charging](EV-Charging)
- [Enphase Export Limit](Enphase-Export-Limit)
