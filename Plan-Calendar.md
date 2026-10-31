<img src="images/banners/plan-calendar.png" alt="Plan Calendar — Upcoming plans and confirmed activity." width="1200">

# Plan calendar and confirmed history

Running calendar entries use the charging sensor's confirmed state-change time or the persisted confirmed climate phase start. Their identity and start stay stable across replans while the forecast end can change. Future windows remain planned times. Unknown/unavailable feedback and unconfirmed climate ownership do not claim an actual start; EV energy estimates describe the remaining planned window. A real EV stop/restart or a new climate phase gets a new start.

The **Plan** calendar retains only events with confirmed activity in per-entry storage, so you can browse earlier dates after replanning, reloading, or restarting Home Assistant. EV charging windows require the charging sensor to report charging; climate windows require committed phase ownership and matching live mode. Confirmed profile changes, EV stops, and climate releases are stored as brief execution entries after a successful adapter outcome. A successful start or schedule service call alone does not establish charging or a climate phase. A committed climate phase is retained when acquisition or a later command finishes after its execution window expires; its end remains an estimate. Recovered feedback for the same phase updates one history entry, and older execution snapshots preserve a newer phase estimate. Confirmation is captured after each device transaction and on device state changes, including short activity between replans, charging feedback delivered after a window expires, and successful actions whose plan was replaced while they ran. Stop feedback preserves valid previous-state evidence for a phase committed during a persistence write. Device feedback uses the latest saved plan, including while its disk write is completing, and preserves its planned windows. The current calendar event and date-range history use the same confirmed execution entries. Skipped, failed, unconfirmed, and cancelled plans are not retained as history. Future windows still follow the latest plan. Recorded windows confirm that activity occurred; their ends are explicitly labelled as estimates when no confirmed stop time was recorded. History has no automatic time or count expiry and remains visible when a device control selector is turned off. Confirmed history was introduced in v1.3.0 and cannot reconstruct events already discarded by older versions. Removing the integration entry removes its history once device recovery evidence is safely resolved. Retained history increases storage size over time.

Export Limit has separate [planned windows, confirmed commands and baseline restoration entries](Enphase-Export-Limit#calendar-windows-and-confirmed-restorations).

## Related pages

- [EV Charging](EV-Charging)
- [Climate and Presence](Climate-and-Presence)
- [Setup and Configuration](Hub-and-Input-Setup)
