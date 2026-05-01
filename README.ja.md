<div align="center">
  <img src="assets/logo.svg" alt="SwitchBot Light icon" width="104">
  <h1>SwitchBot Light</h1>
  <p><strong>CodexからSwitchBot照明を操作するためのSkillです。依存なしのPython CLIも同梱しています。</strong></p>

  <p>
    <a href="./README.md">English</a>
    ·
    <a href="./README.ja.md">日本語</a>
  </p>

  <p>
    <a href="https://github.com/Sunwood-ai-labs/switchbot-light/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Sunwood-ai-labs/switchbot-light/actions/workflows/ci.yml/badge.svg"></a>
    <a href="https://github.com/Sunwood-ai-labs/switchbot-light/actions/workflows/deploy-docs.yml"><img alt="Docs" src="https://github.com/Sunwood-ai-labs/switchbot-light/actions/workflows/deploy-docs.yml/badge.svg"></a>
    <a href="./LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-59D6C4"></a>
    <img alt="Codex Skill" src="https://img.shields.io/badge/Codex-Skill-F9C846">
  </p>
</div>

![SwitchBot Light social card](assets/ogp.svg)

## ✨ できること

SwitchBot Lightは、SwitchBot OpenAPI v1.1を使って、Codexからスマート電球、
ランプ、テープライト、シーリングライトを操作するためのSkillです。

対応している操作:

- デバイス一覧と照明一覧の取得
- 1つの照明または全照明のON/OFF/トグル
- 明るさ、RGB色、色温度の変更
- 時間を区切ったランダム色ループ
- 追加対応コマンド用のraw送信

## 🚀 クイックスタート

CodexのSkillディレクトリにcloneします:

```sh
git clone https://github.com/Sunwood-ai-labs/switchbot-light.git ~/.codex/skills/switchbot-light
```

ローカルの認証情報ファイルを作ります:

```sh
mkdir -p ~/.config/switchbot-light
cp ~/.codex/skills/switchbot-light/.env.example ~/.config/switchbot-light/.env
chmod 600 ~/.config/switchbot-light/.env
```

`~/.config/switchbot-light/.env` を編集します:

```sh
SWITCHBOT_TOKEN=your-open-token
SWITCHBOT_SECRET=your-secret-key
SWITCHBOT_LIGHT=optional-exact-device-name-or-device-id
```

あとはCodexにこう頼めます:

```text
Use $switchbot-light to list my SwitchBot lights.
Use $switchbot-light to turn all lights purple for one minute.
```

## 🧰 CLIの使い方

同梱スクリプトは直接実行できます:

```sh
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py lights
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py on --all
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py color --all "#ff8800"
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py random --all --interval 5 --duration 60
```

名前またはデバイスIDで1つだけ指定できます:

```sh
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py on --device "リビング照明"
```

## 🔐 認証情報

SwitchBotのOpen TokenとSecret KeyはSwitchBotアプリから取得します:

1. SwitchBotアプリを開く
2. Profile -> Settings -> App Versionへ進む
3. App Versionを何度かタップする
4. Developer Optionsを開く
5. TokenとSecret Keyをコピーする

TokenとSecret Keyはパスワード相当です。`.env` はcommitしないでください。
チャットやcommitに出してしまった場合は、SwitchBotアプリでローテーションしてください。

## 📚 ドキュメント

詳しいガイドはGitHub Pagesで公開します:

- [Documentation site](https://sunwood-ai-labs.github.io/switchbot-light/)
- [はじめに](https://sunwood-ai-labs.github.io/switchbot-light/ja/guide/getting-started)
- [使い方](https://sunwood-ai-labs.github.io/switchbot-light/ja/guide/usage)
- [トラブルシュート](https://sunwood-ai-labs.github.io/switchbot-light/ja/guide/troubleshooting)

ローカル確認:

```sh
cd docs
npm install
npm run docs:dev
npm run docs:build
```

## 🧪 品質

このリポジトリには以下を含めています:

- Skill構造、Python構文、ユニットテストのCI
- VitePress docsのGitHub Pages deploy
- 公開して安全な `.env.example`
- SwitchBot Token/Secretのためのセキュリティガイド
- MIT License

## 🗂️ リポジトリ構成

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

## ⚖️ ライセンス

MIT
