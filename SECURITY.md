# Security

SwitchBot API credentials can control devices on a SwitchBot account. Treat
`SWITCHBOT_TOKEN` and `SWITCHBOT_SECRET` like passwords.

## Supported Configuration

Store real credentials outside the repository:

```sh
~/.config/switchbot-light/.env
```

Use `.env.example` only as a public template.

## If A Secret Leaks

1. Rotate the token and secret in the SwitchBot app.
2. Replace the local `.env` values.
3. Remove leaked values from chat logs, commits, or automation logs where possible.

## Reporting Issues

Please report sensitive security issues privately when the hosting platform
supports private advisories. For non-sensitive issues, open a public GitHub
issue with reproduction steps.
