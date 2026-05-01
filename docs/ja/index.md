---
layout: home

hero:
  name: SwitchBot Light
  text: Codexからスマート照明を操作
  tagline: SwitchBot電球、ランプ、テープライト、シーリングライトを扱うCodex SkillとPython CLIです。
  image:
    src: /logo.svg
    alt: SwitchBot Light
  actions:
    - theme: brand
      text: はじめる
      link: /ja/guide/getting-started
    - theme: alt
      text: English
      link: /

features:
  - title: Skill優先
    details: ~/.codex/skills に入れると、Codexが照明操作に使えます。
  - title: CLI同梱
    details: list、on、off、brightness、color、temperature、random、raw を直接実行できます。
  - title: 公開して安全
    details: 本物の認証情報は ~/.config/switchbot-light/.env に置き、リポジトリには入れません。
---

## すぐ使う例

```text
Use $switchbot-light to list my SwitchBot lights.
Use $switchbot-light to run random colors on all lights for one minute.
```

## ドキュメント

- [はじめに](/ja/guide/getting-started)
- [使い方](/ja/guide/usage)
- [Skill設計](/ja/guide/skill-design)
- [トラブルシュート](/ja/guide/troubleshooting)
