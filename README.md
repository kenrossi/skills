# Agent Skills

Public, reusable skills for OpenAI Codex and other agents that support the portable `SKILL.md` format.

## Available skills

| Skill | Description |
| --- | --- |
| [`scheduled-status-update`](openai/scheduled-status-update/) | Configures a recurring, report-only status update from connected work sources. |

## Repository layout

```text
openai/
  <skill-name>/
    SKILL.md
    README.md
    agents/openai.yaml
```

`SKILL.md` contains the portable agent instructions. `agents/openai.yaml` adds optional Codex interface metadata.

## Install

In Codex, ask the skill installer to install the skill from its GitHub or GitLab directory URL. You can also copy the skill directory into your local Codex skills folder and restart Codex.

## Privacy and permissions

Each skill documents its own data boundaries. Review a skill before installing it. The scheduled status update skill uses read-only evidence gathering and requires an explicit choice before reading recurring 1:1 notes.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). By participating, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

MIT. See [LICENSE](LICENSE).
