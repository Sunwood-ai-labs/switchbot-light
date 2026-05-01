# Troubleshooting

## Token Or Secret Is Missing

Create `~/.config/switchbot-light/.env` or pass an explicit file:

```sh
python3 scripts/switchbot_light.py --env-file /path/to/.env lights
```

## Multiple Lights Were Found

List lights:

```sh
python3 scripts/switchbot_light.py lights
```

Then use `--device` with the exact name or device ID:

```sh
python3 scripts/switchbot_light.py on --device "Living Room Bulb"
```

## Device Is Offline

Common SwitchBot API messages:

- `161`: device offline
- `171`: hub device offline
- `190`: device internal error or state is not synchronized

Check the SwitchBot app first. If the device is online there, wait briefly and
try the command again.

## Command Is Not Supported

Status `160` means the target device does not support that command. Confirm the
device type and try a command listed in [Usage](./usage.md).
