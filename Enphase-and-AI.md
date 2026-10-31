<img src="images/banners/enphase-and-ai.png" alt="Enphase and AI — Battery profiles and on-demand explanations." width="1200">

Use **Configure → Enphase** for profile control and **Configure → Safety and troubleshooting** for optional on-demand AI explanations.

## Enphase setup

1. Select **Enphase Profile**, a `select` or `input_select` entity exposing the system profile.
2. Set the exact profile option names available from your source integration.
3. Review **Enphase profile minimum hold** and **Minimum Enphase savings**.
4. Enable **Enphase Profile control**, leave **Automatic control** off, and review the proposed actions and safety check.

| Setting | Default profile name | Planning purpose |
| --- | --- | --- |
| Enphase Restore Profile | AI Optimisation | Normal profile used when profile planning calls for restoration. |
| Enphase Consume Battery Profile | Self-Consumption | Allow the battery to serve local demand or export where the source integration supports it. |
| Enphase Charge Battery Profile | Full Backup | Charge or preserve battery energy according to the source profile's behavior. |

The defaults must match real options on the mapped entity. Profile decisions consider battery reserve, usable capacity, round-trip efficiency, power limits, solar value, tariff value, minimum savings, and hold time. Energy Planner selects profiles; it does not directly command battery charge/discharge power.

## Profile ownership and restoration

Before changing a profile, Energy Planner durably records the original profile. Repeated acquisitions preserve that original baseline. Cancellation, timeout, or uncertain acceptance retains restoration evidence until feedback confirms a safe result.

Safe-state restoration uses the captured original profile for planner-owned state; the configured Restore Profile is also a planning scenario mapping. An entity still loading at startup does not create a restore-failure alert when there is no recorded Enphase ownership. A genuine owned-profile restoration failure remains actionable.

Use **Current state**, **Next actions**, **Decision summary**, and the **Plan** calendar for profile state, timing, reasons, and battery/energy evidence. The separate Enphase plan/current/next sensors are retired.

## AI setup

AI is optional. It uses Home Assistant **AI Task** entities and the `ai_task.generate_data` action; conversation-only agents cannot be selected.

1. Configure an AI Task provider in Home Assistant.
2. Open **Configure → Safety and troubleshooting**.
3. Select **AI task provider**, or leave it empty to use deterministic planning alone.
4. Review **AI troubleshooting timeout**; the default is **20 seconds**.
5. Press **Explain** on the planner device when you want a plan explanation or troubleshooting advice.

A newly created AI Task with state `unknown` is usable immediately. No manual initialization call is needed. A missing or explicitly `unavailable` provider, or missing `ai_task.generate_data` action, makes Explain unavailable.

## Explain behavior and limits

Explain is **on demand**. Automatic background advice and the old AI enabled switch are removed. Each press produces a Home Assistant notification, including pending, not-ready, rate-limited, accepted, rejected, or failed outcomes. Calls are rate-limited, with a **five-minute minimum interval**.

Accepted advice either says no action is needed or gives a complete user action tied to current planner evidence: affected entity or setting, problem, exact next step, expected benefit, and verification. Unsupported fields, malformed values, and incomplete recommendations are rejected. Provider errors do not trigger duplicate requests, and response parsing is bounded.

AI cannot call services or bypass constraints. Missing or rejected advice does not stop deterministic planning. A lack of a worthwhile climate preconditioning window alone is not treated as faulty Climate settings.

<details>
<summary>Example: an Explain result notification</summary>

<img src="images/explain-result.png" alt="Energy Planner explanation notification returning No action needed with a provider-generated description of the current plan" width="487">

*Example of the notification format and a No action needed response. The provider's explanation is advisory; use current Plan health, device feedback, and the safety-check result to assess readiness. This captured response is not general guidance for missing household-load data.*

</details>

## Privacy

The deterministic planner runs locally. Your selected AI Task provider may run locally or in a cloud service; selected planning context goes to that provider when Explain is requested, subject to its privacy, availability, and cost policies.

Energy Planner excludes raw prompts and raw model output from diagnostics and retained advice evidence. The provider may log requests independently, so review its configuration before using Explain.

## Independent Export Limit control

Profile and Export Limit controls have separate selectors, ownership, pauses and allowances. For negative-price export-only operation leave Profile control off; an unowned mapped profile remains untouched and need not be available. See [Enphase Export Limit](Enphase-Export-Limit) for upstream installer access, half-hour tariff coverage, confirmation, exact baseline restoration and planned versus confirmed calendar entries.

## Related pages

- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
