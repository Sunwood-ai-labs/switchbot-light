---
layout: home

hero:
  name: SwitchBot Light
  text: Control smart lights from Codex
  tagline: A Codex skill with a bundled Python CLI for SwitchBot bulbs, lamps, strips, and ceiling lights.
  image:
    src: /logo.svg
    alt: SwitchBot Light
  actions:
    - theme: brand
      text: Get Started
      link: /guide/getting-started
    - theme: alt
      text: 日本語
      link: /ja/

features:
  - title: Skill-first
    details: Install it under ~/.codex/skills and let Codex operate your lights.
  - title: CLI included
    details: Run list, on, off, brightness, color, temperature, random, and raw commands directly.
  - title: Public-safe
    details: Real SwitchBot credentials stay in ~/.config/switchbot-light/.env and out of the repository.
---

## Quick Example

```text
Use $switchbot-light to list my SwitchBot lights.
Use $switchbot-light to run random colors on all lights for one minute.
```

## Documentation Map

- [Getting Started](/guide/getting-started)
- [Usage](/guide/usage)
- [Skill Design](/guide/skill-design)
- [Troubleshooting](/guide/troubleshooting)
