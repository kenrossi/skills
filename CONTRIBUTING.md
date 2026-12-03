# Contributing

Contributions are welcome through issues and pull requests.

## Add or update a skill

1. Place the skill under the appropriate provider directory.
2. Keep the directory name identical to the `name` in `SKILL.md`.
3. Include a clear `description` that explains when the skill should be used.
4. Keep runtime instructions in `SKILL.md`; use `references/`, `scripts/`, and `assets/` only when they materially help the skill.
5. Avoid credentials, personal data, organization-specific assumptions, and fixed local paths.
6. Update the skills table in the root README.
7. Run `python3 scripts/validate_skills.py` before opening a pull request.

## Pull requests

Describe the behavior being added or changed, how it was tested, and any permissions or data-access implications.
