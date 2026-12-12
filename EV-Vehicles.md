<img src="images/banners/ev-vehicles.png" alt="EV Vehicles — Multiple cars sharing one charger." width="1200">

# Multiple cars sharing one charger

## Shared charger and vehicle setup

Configure **EV connected entity**, **EV charging state entity** and **EV charger control** in **Configure → Planner settings → Charger and charging policy**. Then use **Configure → Add vehicle** for each car. Each profile requires its own charging-port sensor, home-presence entity, SOC sensor and target-SOC sensor, plus a ready-by time. Vehicle charging power is optional; leave it blank to inherit the shared charger power. BMW CarData `CONNECTED` / `DISCONNECTED` and location `home` are supported. A home binary sensor may report `on` / `off`. Target SOC is read only: there is no configured target or target fallback.

<details>
<summary>Add a tracked vehicle and map its sensors</summary>

<img src="images/tracked-vehicle.jpg" alt="Add a tracked vehicle and map its sensors" width="580">

</details>

## Automatic and manual vehicle selection

The **EV vehicle** selector offers **Auto**, each vehicle name, and **Manual — no tracked charging**. Auto requires the home charger to be plugged in and exactly one vehicle to be connected at home; another vehicle with missing evidence must be ruled out before identification. **Active EV vehicle** shows the result, with the detection reason in its attributes. Manual vehicle selection overrides identity detection but still requires a plugged-in charger and valid SOC/target readings.

When identification is uncertain, target/SOC is unavailable, or Manual is selected, Energy Planner withholds all EV commands and leaves charging untouched. Selecting Manual invalidates pending starts, stops and retries and releases planner ownership without sending a charger command. Charger-native schedules and limits still apply. Manual can be selected before a guest plugs in and resets to Auto on unplug; its selection survives reloads while still plugged in.

## Physical vehicle swaps

Unplugging ends the session. After another car is plugged in, the planner identifies it and builds a new plan with its SOC, target and ready-by time. Delayed telemetry showing both cars connected causes a wait, never a guess. A car that still reports connected from the previous session cannot be selected automatically again until its port reports disconnected; manual vehicle selection can resolve a missed port update. This handles physical swaps automatically; it does not schedule future cable swaps or promise readiness for cars that are not connected.

## Per-vehicle learning and shared policy

Manual charging overrides reset before a replacement vehicle’s plan is built. Ready-by times and charging characteristics belong to each vehicle; electricity-price policies remain shared. Charging calibration is learned separately from completed charging intervals observed while that car is identified at home. Interrupted, ambiguous and Manual intervals are discarded, including stop/resume or unavailable feedback between planner refreshes; the configured initial SOC-per-kWh estimate is used until sufficient per-car evidence exists. Energy Planner’s **Shared charger power (kW)** describes the charger capacity and reserves load for Manual or unidentified charging. Each Vehicle’s optional **Vehicle charging power override (kW)** is for cars that charge more slowly; planning uses the lower of the override and shared charger power. Existing configured vehicle power remains an override; clear it to follow future shared charger power changes. SOC, target SOC, ready-by and the initial SOC-per-kWh estimate are configured only on the Vehicle once profiles are enabled. The initial SOC-per-kWh estimate is under **Advanced calibration**, with a default for new vehicles. Shared electricity-price and charging policies remain in Energy Planner’s **Charger and charging policy** section.

## Migration and profile changes

Existing single-vehicle configurations continue unchanged until profiles are added. Configure **every** tracked car before enabling Auto control. Once profiles are enabled, old single-car SOC/target mappings are ignored, including after the last profile is removed. Removing profiles never silently reactivates the old mapping. Use **Configure → Edit vehicle** to edit a profile and **Configure → Remove vehicle** to remove it; `set_ev_ready_by` updates the currently identified or manually selected tracked vehicle. Ready-by changes replan without reloading the integration or restoring other devices. A new installation can save charger connection and charging feedback before adding its first vehicle.

## Grid reservations

Manual and unidentified charging still reserve the configured charging power in household load and cost projections, conservatively throughout the horizon until feedback confirms charging has stopped or the cable is unplugged. No EV commands are issued in these modes. Confirmed unplug events release the previous session’s grid reservation, including rapid swaps between refreshes, during pending storage writes, or immediately after a charger-state outage. Port-disconnect evidence is saved even while no vehicle is selected, so a reload cannot reinstate a cleared stale-connection block.

## Related pages

- [EV Charging](EV-Charging)
- [Setup and Configuration](Hub-and-Input-Setup)
