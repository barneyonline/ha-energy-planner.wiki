<img src="images/banners/plan-calendar.png" alt="Plan Calendar — Upcoming plans and confirmed activity." width="1200">

# Plan calendar and confirmed history

Running calendar entries use the charging sensor's confirmed state-change time or the persisted confirmed climate phase start. Their identity and start stay stable across replans while the forecast end can change. Future windows remain planned times. Unknown/unavailable feedback and unconfirmed climate ownership do not claim an actual start; EV energy estimates describe the remaining planned window. A real EV stop/restart or a new climate phase gets a new start.

The **Plan** calendar keeps up to **1,000 confirmed records from the last 365 days** per entry. History survives replanning, restarts and turning off a control area. Removing the entry clears its history once recovery is resolved.

- EV charging needs confirmation from the charging sensor. Climate activity needs a committed phase and matching live mode.
- Confirmed profile changes, EV stops and climate releases appear as brief events. Skipped, failed or unconfirmed plans stay out of history.
- An estimated end time means the start was confirmed but a stop has not been observed.

Export Limit has separate [planned windows, confirmed commands and baseline restoration entries](Enphase-Export-Limit#calendar-windows-and-confirmed-restorations).

## Related pages

- [EV Charging](EV-Charging)
- [Climate and Presence](Climate-and-Presence)
- [Setup and Configuration](Hub-and-Input-Setup)
