# Scheduled Status Update

A report-only skill that configures recurring status updates from connected work sources.

## What it does

- Asks one setup question at a time.
- Rechecks available evidence sources on every run.
- Covers all evidenced work in the chosen scope.
- Separates the user's work from adjacent team activity.
- Produces concise, plain-language updates for a manager.
- Never proposes or performs external actions.

## Privacy

Recurring 1:1 notes require a separate yes/no choice. When enabled, the skill uses only work updates, commitments, decisions, dependencies, and blockers. It excludes personal, health, family, performance, rating, compensation, career, and other sensitive content unless explicitly requested.

## Install

Ask the Codex skill installer to install this directory from its GitHub or GitLab URL, or copy this folder into your Codex skills directory and restart Codex.

## Use

Invoke `$scheduled-status-update` and answer the guided setup questions. The skill will summarize the final configuration before creating or updating an automation.

## Contents

- `SKILL.md` — portable runtime instructions.
- `agents/openai.yaml` — optional Codex display metadata.

## License

MIT. See the repository-level license.
