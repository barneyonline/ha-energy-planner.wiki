<img src="images/banners/enphase-and-ai.svg" alt="Enphase and AI banner" width="100%">

Use this page to configure Enphase system profile planning and optional local AI Task advice.

## Contents

- [Enphase setup](#enphase-setup)
- [Profile mapping](#profile-mapping)
- [Enphase plan entities](#enphase-plan-entities)
- [AI setup](#ai-setup)
- [AI behavior and limits](#ai-behavior-and-limits)
- [Related pages](#related-pages)

## Enphase setup

1. Open the Energy Planner integration page.
2. Choose **Enphase**.
3. Select the Enphase profile select entity.
4. Configure the profile names for each scenario.
5. Press **Replan**.

Energy Planner expects a selectable entity for the current Enphase system profile. The recommended source is [barneyonline/ha-enphase-energy](https://github.com/barneyonline/ha-enphase-energy), or an equivalent integration exposing the system profile as a select entity.

## Profile mapping

Energy Planner uses explicit scenario names instead of hard-coded profile behavior.

| Scenario | Typical profile | Meaning |
| --- | --- | --- |
| Restore Profile | AI Optimisation | Restore when planner ownership ends or arbitrage is no longer justified. |
| Consume Battery Profile | Self-Consumption | Use when the planner wants the battery to serve local load or export. |
| Charge Battery Profile | Full Backup | Use when the planner wants to charge or preserve battery energy. |

The Enphase reconfigure flow includes a dedicated **Enphase Profiles** step for changing these mappings.

## Enphase plan entities

The Enphase device exposes:

- **Enphase plan**
- **Enphase current state**
- **Enphase next state**

The plan attributes include:

- current profile
- next planned profile
- 24-hour timeline
- planned profile actions
- estimated battery charge/discharge in kWh where available
- issue list

## AI setup

AI is optional. Energy Planner supports AI Task entities, not conversation agents.

1. Install and configure an AI Task provider.
2. Open the Energy Planner integration page.
3. Choose **AI**.
4. Select the AI Task entity.
5. Turn on **AI enabled** only when you want advisory calls.

One possible provider is [jekalmin/extended_openai_conversation](https://github.com/jekalmin/extended_openai_conversation), when configured to expose an AI Task entity.

## AI behavior and limits

AI is advisory only:

- It cannot call services.
- It cannot bypass hard constraints.
- Unsupported response fields are rejected.
- Advice is rate-limited.
- Raw prompts and raw model output are not stored in diagnostics.
- Rejected advice includes a rejection reason and detail where available.

The AI device exposes:

- latest advice status
- rejection reason
- rejected detail
- reasoning summary
- accepted bounded suggestions

If AI advice is missing or rejected, the deterministic planner still runs.

## Related pages

- [Energy Planning](Energy-Planning)
- [Safety and Production](Safety-and-Production)
- [Troubleshooting](Troubleshooting)
