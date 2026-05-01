# SwitchBot API Notes

Use the SwitchBot OpenAPI v1.1 cloud API.

## Credentials

Users get `SWITCHBOT_TOKEN` and `SWITCHBOT_SECRET` from the SwitchBot app:

1. Open SwitchBot.
2. Go to Profile -> Settings -> App Version.
3. Tap App Version several times.
4. Open Developer Options.
5. Copy Token and Secret Key.

Treat both values like passwords.

## Light Commands

Send commands to `/devices/{deviceId}/commands` with:

```json
{
  "commandType": "command",
  "command": "setColor",
  "parameter": "255:136:0"
}
```

Useful commands:

- `turnOn` with `default`
- `turnOff` with `default`
- `toggle` with `default`
- `setBrightness` with `"1"` through `"100"`
- `setColor` with `"R:G:B"`
- `setColorTemperature` with Kelvin strings such as `"4000"`

## Common Status Codes

- `100`: success
- `151`: device type error
- `152`: device not found
- `160`: command not supported
- `161`: device offline
- `171`: hub device offline
- `190`: device internal error or state is not synchronized
