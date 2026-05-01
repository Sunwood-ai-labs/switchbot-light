# 使い方

## デバイス一覧

```sh
python3 scripts/switchbot_light.py list
python3 scripts/switchbot_light.py lights
```

## 電源操作

```sh
python3 scripts/switchbot_light.py on --all
python3 scripts/switchbot_light.py off --all
python3 scripts/switchbot_light.py toggle --device "リビング照明"
```

## 明るさ

```sh
python3 scripts/switchbot_light.py brightness --device "リビング照明" 60
```

明るさは `1` から `100` です。

## 色

```sh
python3 scripts/switchbot_light.py color --device "リビング照明" "#ff8800"
python3 scripts/switchbot_light.py color --all purple
python3 scripts/switchbot_light.py color --all 255:64:160
```

対応する色名: `red`, `green`, `blue`, `white`, `warm`, `orange`,
`yellow`, `pink`, `purple`, `cyan`

## 色温度

```sh
python3 scripts/switchbot_light.py temperature --device "リビング照明" 4000
```

色温度は `2700` から `6500` です。

## ランダム色

```sh
python3 scripts/switchbot_light.py random --all --interval 5 --duration 60
```

Skillの手順では、ランダムループは必ず時間を区切り、10分を超える場合はCodexが確認するようにしています。

## rawコマンド

```sh
python3 scripts/switchbot_light.py raw --device "リビング照明" setColor 255:0:0
```

対象デバイスが対応しているコマンドだけに使ってください。
