<img src="images/banners/enphase-and-ai.png" alt="Enphase and AI — Battery profiles, AI scheduling and explanations." width="1200">

Open **Configure → Planner settings**. Use **Enphase** for profile mappings and **AI and notifications** for planning and explanations. You can use either independently.

## Enphase setup

1. Select **Enphase Profile**, a `select` or `input_select` entity exposing the system profile.
2. Confirm the offered profile for each role. Check any ambiguous labels against your Enphase integration.
3. Use **Advanced settings → Enphase** to adjust existing roles or review previously customised hold and savings thresholds.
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

Open **Configure → Planner settings → AI and notifications**. Use a Home Assistant **AI Task** entity. Conversation-only agents are unsupported.

| Goal | Choose |
| --- | --- |
| Local planning | Leave **Decision source** on **Deterministic** (default). |
| On-demand advice | Set **AI Task provider** and press **Explain** on the planner device. This does not change the schedule. |
| Scheduled AI planning | Set **Decision source** to **AI**. It uses the same provider unless you choose **Separate scheduled planning provider**, which also works without Explain configured. |

In **Review**, inspect the proposed windows in **Plan** and validation results in **Next actions**. In **Automatic**, only locally validated actions can run. Changing source or provider retires the previous schedule and preserves arming. New commands wait for a valid plan.

With steady inputs the default interval is 15 minutes. Material changes or **Replan** can request an earlier update after the minimum interval (default 5 minutes). Adjust it under **Advanced settings → Safety and troubleshooting**. Shorter intervals can increase provider costs.

<details>
<summary>AI Task provider, fallback notifications and decision source</summary>

<img src="images/ai-decision-source.jpg" alt="AI Task provider, fallback notifications and decision source" width="580">

</details>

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

Scheduled AI planning sends forecasts, energy readings and relevant equipment and comfort targets automatically in both Review and Automatic. Explain sends context only when requested. A remote provider may process this data outside Home Assistant. [Review what is shared](https://github.com/barneyonline/ha-energy-planner/blob/v1.9.1/docs/ai-decision-mode.md#what-the-provider-receives).

Energy Planner excludes raw prompts and raw model output from diagnostics and retained advice evidence. The provider may log requests independently, so review its configuration before using Explain.

## Independent Export Limit control

Profile and Export Limit controls have separate selectors, ownership, pauses and allowances. For negative-price export-only operation leave Profile control off; an unowned mapped profile remains untouched and need not be available. See [Enphase Export Limit](Enphase-Export-Limit) for upstream installer access, half-hour tariff coverage, confirmation, exact baseline restoration and planned versus confirmed calendar entries.

## Related pages

- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
