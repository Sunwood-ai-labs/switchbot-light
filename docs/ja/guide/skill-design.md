# Skill設計

## Codexが読むファイル

- `SKILL.md`: Skillをいつ、どう使うかを説明します。
- `agents/openai.yaml`: UIメタデータとデフォルトプロンプトです。
- `references/api-notes.md`: コマンドやトラブルシュートの詳細です。

## Codexが実行するファイル

- `scripts/switchbot_light.py`: SwitchBot OpenAPIを呼び出します。

このスクリプトは依存なしで、Python標準ライブラリだけを使います:

- SwitchBot OpenAPI v1.1署名
- `.env` 読み込み
- CLI引数処理
- JSONリクエスト

## 認証情報の探索順

CLIは次の順番で確認します:

1. `--env-file <path>`
2. `SWITCHBOT_ENV_FILE`
3. カレントディレクトリの `.env`
4. `~/.config/switchbot-light/.env`
5. 既にexport済みの環境変数

## 安全側の初期設定

- 認証情報はリポジトリに保存しません。
- `.env` と `.env.*` はignoreします。
- ランダム色ループはduration指定が前提です。
- 10分を超えるループはCodexが確認するようにしています。
