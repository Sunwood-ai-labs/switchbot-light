# はじめに

## Skillをインストール

CodexのSkillディレクトリにcloneします:

```sh
git clone https://github.com/Sunwood-ai-labs/switchbot-light.git ~/.codex/skills/switchbot-light
```

## 認証情報を設定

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

## SwitchBot API認証情報を取得

1. SwitchBotアプリを開く
2. Profile -> Settings -> App Versionへ進む
3. App Versionを何度かタップする
4. Developer Optionsを開く
5. TokenとSecret Keyをコピーする

## 最初の確認

Codexに頼みます:

```text
Use $switchbot-light to list my SwitchBot lights.
```

CLIを直接使うこともできます:

```sh
python3 ~/.codex/skills/switchbot-light/scripts/switchbot_light.py lights
```
