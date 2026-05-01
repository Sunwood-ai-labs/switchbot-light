# Usage

## List Devices

```sh
python3 scripts/switchbot_light.py list
python3 scripts/switchbot_light.py lights
```

## Power

```sh
python3 scripts/switchbot_light.py on --all
python3 scripts/switchbot_light.py off --all
python3 scripts/switchbot_light.py toggle --device "Living Room Bulb"
```

## Brightness

```sh
python3 scripts/switchbot_light.py brightness --device "Living Room Bulb" 60
```

Brightness accepts `1` through `100`.

## Color

```sh
python3 scripts/switchbot_light.py color --device "Living Room Bulb" "#ff8800"
python3 scripts/switchbot_light.py color --all purple
python3 scripts/switchbot_light.py color --all 255:64:160
```

Supported color names: `red`, `green`, `blue`, `white`, `warm`, `orange`,
`yellow`, `pink`, `purple`, and `cyan`.

## Color Temperature

```sh
python3 scripts/switchbot_light.py temperature --device "Living Room Bulb" 4000
```

Color temperature accepts `2700` through `6500`.

## Random Colors

```sh
python3 scripts/switchbot_light.py random --all --interval 5 --duration 60
```

The skill guidance asks Codex to keep random loops bounded and confirm before
running loops longer than 10 minutes.

## Raw Commands

```sh
python3 scripts/switchbot_light.py raw --device "Living Room Bulb" setColor 255:0:0
```

Use raw commands only when the target device supports the command.
