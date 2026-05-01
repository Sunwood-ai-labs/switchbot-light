# Getting Started

## Install The Skill

Clone the repository into the Codex skills directory:

```sh
git clone https://github.com/Sunwood-ai-labs/switchbot-light.git ~/.codex/skills/switchbot-light
```

## Configure Credentials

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

## Get SwitchBot API Credentials

1. Open the SwitchBot app.
2. Go to Profile -> Settings -> App Version.
3. Tap App Version several times.
4. Open Developer Options.
5. Copy Token and Secret Key.

## First Check

Ask Codex:

```text
Use $switchbot-light to list my SwitchBot lights.
```

Or run the CLI directly:

```sh
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py lights
```
