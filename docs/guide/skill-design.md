# Skill Design

## Files Codex Reads

- `SKILL.md` explains when and how to use the skill.
- `agents/openai.yaml` provides UI metadata and a default prompt.
- `references/api-notes.md` gives command and troubleshooting details when needed.

## Files Codex Executes

- `scripts/switchbot_light.py` performs SwitchBot OpenAPI calls.

The script is dependency-free and uses Python standard library modules for:

- SwitchBot OpenAPI v1.1 signing
- `.env` loading
- CLI argument parsing
- JSON requests

## Credential Search Order

The CLI checks:

1. `--env-file <path>`
2. `SWITCHBOT_ENV_FILE`
3. `.env` in the current working directory
4. `~/.config/switchbot-light/.env`
5. Already-exported environment variables

## Safety Defaults

- Credentials are never stored in the repository.
- `.env` and `.env.*` are ignored.
- Random color loops require a duration.
- Codex is instructed to ask before running loops longer than 10 minutes.
