<div align="center">
  <img src="assets/logo.svg" alt="SwitchBot Light icon" width="104">
  <h1>SwitchBot Light</h1>
  <p><strong>A Codex skill for controlling SwitchBot smart lights with a bundled dependency-free Python CLI.</strong></p>

  <p>
    <a href="./README.ja.md">日本語</a>
    ·
    <a href="./README.md">English</a>
  </p>

  <p>
    <a href="https://github.com/Sunwood-ai-labs/switchbot-light/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Sunwood-ai-labs/switchbot-light/actions/workflows/ci.yml/badge.svg"></a>
    <a href="https://github.com/Sunwood-ai-labs/switchbot-light/actions/workflows/deploy-docs.yml"><img alt="Docs" src="https://github.com/Sunwood-ai-labs/switchbot-light/actions/workflows/deploy-docs.yml/badge.svg"></a>
    <a href="./LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-59D6C4"></a>
    <img alt="Codex Skill" src="https://img.shields.io/badge/Codex-Skill-F9C846">
  </p>
</div>

![SwitchBot Light social card](assets/ogp.svg)

## ✨ What It Does

SwitchBot Light gives Codex a reliable way to operate SwitchBot bulbs, lamps,
strip lights, and ceiling lights through the SwitchBot OpenAPI v1.1.

It supports:

- Listing all devices and light-like devices
- Turning one light or all lights on, off, or toggled
- Setting brightness, RGB color, and color temperature
- Running bounded random color loops
- Sending raw SwitchBot commands when a device supports something extra

## 🚀 Quick Start

Install the skill by cloning it into your Codex skills directory:

```sh
git clone https://github.com/Sunwood-ai-labs/switchbot-light.git ~/.codex/skills/switchbot-light
```

Create a local credential file:

```sh
mkdir -p ~/.config/switchbot-light
cp ~/.codex/skills/switchbot-light/.env.example ~/.config/switchbot-light/.env
chmod 600 ~/.config/switchbot-light/.env
```

Edit `~/.config/switchbot-light/.env`:

```sh
SWITCHBOT_TOKEN=your-open-token
SWITCHBOT_SECRET=your-secret-key
SWITCHBOT_LIGHT=optional-exact-device-name-or-device-id
```

Then ask Codex:

```text
Use $switchbot-light to list my SwitchBot lights.
Use $switchbot-light to turn all lights purple for one minute.
```

## 🧰 CLI Usage

The bundled script can also be run directly:

```sh
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py lights
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py on --all
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py color --all "#ff8800"
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py random --all --interval 5 --duration 60
```

Use a specific light by exact name or device ID:

```sh
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py on --device "Living Room Bulb"
```

## 🔐 Credentials

Get your SwitchBot Open Token and Secret Key from the SwitchBot app:

1. Open SwitchBot.
2. Go to Profile -> Settings -> App Version.
3. Tap App Version several times.
4. Open Developer Options.
5. Copy Token and Secret Key.

Treat both values like passwords. Do not commit `.env`. If a token or secret is
shared in chat or committed by mistake, rotate it in the SwitchBot app.

## 📚 Documentation

The full guide is published with GitHub Pages:

- [Documentation site](https://sunwood-ai-labs.github.io/switchbot-light/)
- [Getting started](https://sunwood-ai-labs.github.io/switchbot-light/guide/getting-started)
- [Usage](https://sunwood-ai-labs.github.io/switchbot-light/guide/usage)
- [Troubleshooting](https://sunwood-ai-labs.github.io/switchbot-light/guide/troubleshooting)

Local docs commands:

```sh
cd docs
npm install
npm run docs:dev
npm run docs:build
```

## 🧪 Quality

This repository includes:

- CI for Skill structure, Python syntax, and unit tests
- GitHub Pages deployment for VitePress docs
- Public-safe `.env.example`
- Security guidance for SwitchBot tokens and secrets
- MIT license

## 🗂️ Repository Layout

```text
.
├── SKILL.md
├── agents/openai.yaml
├── scripts/switchbot_light.py
├── references/api-notes.md
├── docs/
├── tests/
└── assets/
```

## ⚖️ License

MIT
