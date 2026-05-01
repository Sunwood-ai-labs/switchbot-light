---
name: switchbot-light
description: Control SwitchBot smart lights from Codex. Use when the user asks to list SwitchBot devices, find light names, turn SwitchBot bulbs/lamps/strip lights on or off, change brightness, set RGB colors or color temperature, run random color loops, or send SwitchBot light commands through the SwitchBot OpenAPI.
---

# SwitchBot Light

## Core Workflow

Use the bundled CLI at `scripts/switchbot_light.py` for all device operations.
Resolve the script path relative to this `SKILL.md`.

Run commands with:

```sh
python3 /path/to/switchbot-light/scripts/switchbot_light.py <command>
```

The script reads credentials from environment variables or a `.env` file:

- `SWITCHBOT_TOKEN`
- `SWITCHBOT_SECRET`
- `SWITCHBOT_LIGHT` for an optional default device name or device ID

Search for credentials in this order:

1. `--env-file <path>` when supplied
2. `SWITCHBOT_ENV_FILE` when set
3. `.env` in the current working directory
4. `~/.config/switchbot-light/.env`
5. Already-exported environment variables

Never echo, log, commit, or include real tokens or secret keys in final answers.
If credentials were pasted into chat, recommend rotating them after setup.

## Common Commands

List all devices:

```sh
python3 scripts/switchbot_light.py list
```

List only detected lights:

```sh
python3 scripts/switchbot_light.py lights
```

Turn on all lights:

```sh
python3 scripts/switchbot_light.py on --all
```

Turn on one light:

```sh
python3 scripts/switchbot_light.py on --device "Living Room Bulb"
```

Set color:

```sh
python3 scripts/switchbot_light.py color --device "Living Room Bulb" "#ff8800"
python3 scripts/switchbot_light.py color --device "Living Room Bulb" purple
python3 scripts/switchbot_light.py color --all 255:64:160
```

Run random colors every 5 seconds for 1 minute:

```sh
python3 scripts/switchbot_light.py random --all --interval 5 --duration 60
```

## Operating Guidance

- For "照明の名前を出して", run `lights`.
- For explicit user requests to change a light state, execute the command directly.
- For ambiguous device targets, run `lights` first and choose only when there is a single match; otherwise ask which light.
- Prefer `--all` when the user says "全部", "両方", "all lights", or asks for a room-wide effect.
- Use `#RRGGBB`, `R:G:B`, or supported names: `red`, `green`, `blue`, `white`, `warm`, `orange`, `yellow`, `pink`, `purple`, `cyan`.
- Keep random loops bounded. Confirm before running longer than 10 minutes.
- If a command fails with offline or hub errors, report the exact device and API message, then suggest checking SwitchBot app connectivity.

## Reference

Read `references/api-notes.md` only when command support, auth details, or troubleshooting codes are needed.
