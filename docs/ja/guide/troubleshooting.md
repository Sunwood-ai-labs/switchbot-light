# トラブルシュート

## TokenまたはSecretがない

`~/.config/switchbot-light/.env` を作るか、明示的にファイルを指定します:

```sh
python3 scripts/switchbot_light.py --env-file /path/to/.env lights
```

## 複数の照明が見つかる

照明一覧を出します:

```sh
python3 scripts/switchbot_light.py lights
```

その後、正確な名前またはデバイスIDを `--device` に指定します:

```sh
python3 scripts/switchbot_light.py on --device "リビング照明"
```

## デバイスがオフライン

よくあるSwitchBot APIメッセージ:

- `161`: device offline
- `171`: hub device offline
- `190`: device internal error or state is not synchronized

まずSwitchBotアプリで状態を確認してください。アプリ上でオンラインなら、少し待って再実行します。

## コマンドが対応していない

Status `160` は、そのデバイスがコマンドに対応していないという意味です。
デバイス種別を確認し、[使い方](./usage.md) にあるコマンドを試してください。
