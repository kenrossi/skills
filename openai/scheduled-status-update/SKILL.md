---
name: scheduled-status-update
description: Configure or revise a recurring, report-only status automation that gathers evidence from connected work sources. Use for weekly, daily, or custom progress reports that require choices about cadence, sources, scope, privacy, and format.
---

# Scheduled Status Update

Create a recurring evidence-based status report after collecting the user's preferences. This workflow is read-only: it summarizes work but never proposes or performs actions.

## Guided setup

Ask exactly one question at a time and wait for the answer. For each question, provide a compact set of mutually exclusive choices, put the recommended choice first, and allow a custom answer.

Ask unanswered questions in this order:

1. **Frequency:** Weekly (**Recommended**), every two weeks, every weekday, daily, monthly, or custom.
2. **Days:** derive choices from the frequency. For weekly, offer Friday (**Recommended**), Monday, Tuesday, or custom day(s). Confirm implied days for daily or weekday schedules.
3. **Time:** 4:00 PM (**Recommended**), 8:00 AM, 9:00 AM, or custom.
4. **Timezone:** detected user timezone (**Recommended**), UTC, or custom. Display the detected timezone.
5. **Reporting window:** since the previous report (**Recommended**), previous calendar week, trailing seven days, or custom.
6. **Format:** concise manager-ready bullets (**Recommended**), executive summary, detailed project-by-project report, or custom. Ask one follow-up question when a custom structure is selected.
7. **Sources:** perform the live source inventory below, then offer all available relevant sources (**Recommended**), work-management and code only, communications and meetings only, or custom. List the currently usable sources under each choice.
8. **1:1 notes:** explain that **Yes** includes only work updates, commitments, decisions, dependencies, and blockers. It excludes personal matters, health or family details, performance discussions, ratings, compensation, career concerns, and other sensitive content. Offer **Yes—include work-related 1:1 content (Recommended)** and **No—do not open or use 1:1 notes**. This requires an explicit choice; selecting all sources does not imply consent.
9. **Project focus:** all detected work (**Recommended**) or custom projects/themes.
10. **Destination:** current thread (**Recommended**), existing named thread, or standalone scheduled task.

Record choices already supplied and skip those questions. After the final answer, summarize the configuration and request one confirmation before creating or updating the automation.

## Live source inventory

Immediately before the Sources question, inspect configured connectors, tools exposed in the session, and relevant local sources. When practical, use a lightweight read-only check instead of treating configuration as proof of availability.

Present:

- **Sources available now:** connected data sources and usable local sources that can provide report evidence.
- **Configured but unavailable:** installed sources that lack tools, fail a safe check, require authentication or access, or are disabled. Give a short reason when known.

Never expose credentials, tokens, environment values, callback URLs, or secrets. Mark an unverifiable source as **unverified**, not available.

Build source choices dynamically:

1. **All available relevant sources (Recommended):** every usable evidence source.
2. **Work management and code only:** available issue trackers, knowledge bases, source-control systems, local repositories, task history, design files, and whiteboards.
3. **Communications and meetings only:** available email, calendar, meeting notes, documents, and team chat.
4. **Custom sources:** user-selected items from the available list.

Treat the source choice as a category policy rather than a frozen list. Recheck availability on every scheduled run. Automatically include newly usable sources in the selected category and continue without sources that become unavailable.

Recurring 1:1 notes are always a separate opt-in source. Never inspect them when the user selects No.

## Existing automation

Inspect existing automation configuration before creating anything. Update a matching automation instead of creating a duplicate, preserving its identifier, destination, status, notification policy, and unrelated settings unless the user requests a change.

Use the product's automation capability. Prefer a thread heartbeat unless the user explicitly requests a standalone scheduled task. Keep raw scheduling syntax out of the user-facing response.

## Report behavior

Build an automation prompt that:

- Defines the reporting period and chosen structure.
- Uses read-only operations across selected, currently available sources.
- Rechecks source availability on every run.
- Covers all evidenced work in scope, deduplicates repeated evidence, and separates the user's work from adjacent team activity.
- When explicitly enabled, reads only the latest dated 1:1 sections that overlap the reporting period and extracts work updates, commitments, decisions, dependencies, and blockers. It excludes personal, health, family, performance, rating, compensation, career, and other sensitive content unless explicitly requested.
- Groups evidence by project, initiative, customer, or theme and links useful work items when practical.

Write for the user's manager in direct, ordinary language:

- State the actual work and its stage with terms such as *continued*, *revised*, *began*, or *completed*. Never imply completion when evidence only shows work started or continued.
- Preserve the user's project terminology and meaningful distinctions between work streams.
- Add a short reason or consequence when supported, especially who will use the work or what the work preserves.
- Include meeting information only when it changed the work, added useful context, established a decision, or identified a dependency. Meeting attendance alone is not an accomplishment.
- Name relevant collaborators, customers, researchers, or stakeholder groups when the evidence supports it.
- Keep **Risks / Issues** factual and short. Do not turn ordinary unfinished work into a risk; say **No active blockers** when appropriate.
- Use **Key Decisions** for concrete choices about work streams, scope, or ownership. When useful, add neutral attribution such as `(manager 1:1)` or `(project review)`.
- Use **Customers & Partners** for specific research, feedback, testing, or collaboration.

Avoid corporate filler and unsupported claims. Do not replace evidence with vague language about readiness, alignment, stability, delivery movement, or business impact. Omit interface states, navigation paths, validation steps, test mechanics, and deployment mechanics unless they materially affect feedback, risk, or a decision.

Do not include a Sources Checked section or expose connector discovery, availability checks, automation configuration, or other collection mechanics in the report. Mention a missing source only when it materially limits confidence.

This is a report-only automation. It must not propose follow-up actions, send messages, post comments, edit issues or documents, create events, change permissions, approve requests, or perform other external writes.

## Finish

After the automation change is confirmed, report its name, schedule in the user's timezone, selected format, source categories, 1:1-notes choice, destination, and report-only scope. Never claim an unavailable connector works because it is configured.
