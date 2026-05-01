#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


API_BASE = "https://api.switch-bot.com/v1.1"

LIGHT_DEVICE_TYPES = {
    "Color Bulb",
    "Strip Light",
    "Ceiling Light",
    "Ceiling Light Pro",
    "Floor Lamp",
    "Strip Light 3",
    "LED Strip Light 3",
    "RGBICWW Strip Light",
    "RGBICWW Floor Lamp",
    "RGBIC Neon Wire Rope Light",
    "RGBIC Neon Rope Light",
    "Candle Warmer Lamp",
}

API_MESSAGES = {
    100: "success",
    151: "device type error",
    152: "device not found",
    160: "command not supported",
    161: "device offline",
    171: "hub device offline",
    190: "device internal error or state is not synchronized",
}


class SwitchBotError(RuntimeError):
    pass


def candidate_env_files(explicit_path: Optional[str]) -> List[Path]:
    if explicit_path:
        return [Path(explicit_path).expanduser()]

    env_path = os.environ.get("SWITCHBOT_ENV_FILE")
    if env_path:
        return [Path(env_path).expanduser()]

    return [
        Path.cwd() / ".env",
        Path.home() / ".config" / "switchbot-light" / ".env",
    ]


def load_dotenv(path: Path) -> bool:
    if not path.exists():
        return False

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value
    return True


def load_config(explicit_path: Optional[str]) -> Optional[Path]:
    loaded_from = None
    for path in candidate_env_files(explicit_path):
        if load_dotenv(path):
            loaded_from = path
            break
    return loaded_from


def env_required(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise SwitchBotError(
            f"{name} is not set. Export it or create ~/.config/switchbot-light/.env."
        )
    return value


def build_headers() -> Dict[str, str]:
    token = env_required("SWITCHBOT_TOKEN")
    secret = env_required("SWITCHBOT_SECRET")
    nonce = str(uuid.uuid4())
    timestamp_ms = str(int(round(time.time() * 1000)))
    string_to_sign = f"{token}{timestamp_ms}{nonce}".encode("utf-8")
    signature = base64.b64encode(
        hmac.new(secret.encode("utf-8"), string_to_sign, hashlib.sha256).digest()
    ).decode("utf-8")

    return {
        "Authorization": token,
        "Content-Type": "application/json; charset=utf8",
        "sign": signature,
        "nonce": nonce,
        "t": timestamp_ms,
    }


def request_json(method: str, path: str, body: Optional[Any] = None) -> Dict[str, Any]:
    data = None if body is None else json.dumps(body).encode("utf-8")
    request = urllib.request.Request(
        f"{API_BASE}{path}",
        data=data,
        headers=build_headers(),
        method=method,
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            payload = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SwitchBotError(f"HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise SwitchBotError(f"network error: {exc.reason}") from exc

    try:
        result = json.loads(payload)
    except json.JSONDecodeError as exc:
        raise SwitchBotError(f"invalid JSON response: {payload}") from exc

    status_code = result.get("statusCode")
    if status_code != 100:
        fallback = API_MESSAGES.get(status_code, "unknown SwitchBot API error")
        message = result.get("message") or fallback
        raise SwitchBotError(f"SwitchBot API status {status_code}: {message}")

    return result


def get_devices() -> Dict[str, Any]:
    return request_json("GET", "/devices")


def flatten_devices(payload: Dict[str, Any]) -> List[Dict[str, Any]]:
    body = payload.get("body") or {}
    devices = list(body.get("deviceList") or [])

    for device in body.get("infraredRemoteList") or []:
        copied = dict(device)
        copied.setdefault("deviceType", copied.get("remoteType", "Infrared Remote"))
        copied["isInfraredRemote"] = True
        devices.append(copied)

    return devices


def is_light_device(device: Dict[str, Any]) -> bool:
    device_type = str(device.get("deviceType") or device.get("remoteType") or "")
    return device_type in LIGHT_DEVICE_TYPES or "Light" in device_type


def light_devices() -> List[Dict[str, Any]]:
    return [device for device in flatten_devices(get_devices()) if is_light_device(device)]


def looks_like_device_id(value: str) -> bool:
    normalized = value.replace(":", "").replace("-", "")
    return len(normalized) >= 10 and all(
        char in "0123456789abcdefABCDEF" for char in normalized
    )


def format_device(device: Dict[str, Any]) -> str:
    name = device.get("deviceName") or "(unnamed)"
    device_id = device.get("deviceId") or "(no id)"
    device_type = device.get("deviceType") or device.get("remoteType") or "(unknown)"
    hub = device.get("hubDeviceId")
    hub_suffix = f", hub={hub}" if hub else ""
    return f"{name} [{device_type}] id={device_id}{hub_suffix}"


def resolve_device_id(selector: Optional[str]) -> str:
    selector = selector or os.environ.get("SWITCHBOT_LIGHT")
    if selector and looks_like_device_id(selector):
        return selector

    devices = flatten_devices(get_devices())
    if selector:
        matches = [
            device
            for device in devices
            if selector
            in {
                str(device.get("deviceId") or ""),
                str(device.get("deviceName") or ""),
            }
        ]
        if len(matches) == 1:
            return str(matches[0]["deviceId"])
        if len(matches) > 1:
            names = ", ".join(format_device(device) for device in matches)
            raise SwitchBotError(f"multiple devices matched {selector!r}: {names}")
        raise SwitchBotError(f"device not found: {selector!r}")

    lights = [device for device in devices if is_light_device(device)]
    if len(lights) == 1:
        return str(lights[0]["deviceId"])
    if not lights:
        raise SwitchBotError("no light-like devices were found. Run `lights` to check.")

    names = "\n".join(f"  {format_device(device)}" for device in lights)
    raise SwitchBotError(
        "multiple light-like devices were found. Choose one with --device:\n" + names
    )


def target_devices(args: argparse.Namespace) -> List[Tuple[str, str]]:
    if getattr(args, "all", False):
        devices = light_devices()
        if not devices:
            raise SwitchBotError("no light-like devices were found. Run `lights` to check.")
        return [
            (str(device["deviceId"]), str(device.get("deviceName") or device["deviceId"]))
            for device in devices
        ]

    device_id = resolve_device_id(args.device)
    return [(device_id, args.device or os.environ.get("SWITCHBOT_LIGHT") or device_id)]


def send_command(device_id: str, command: str, parameter: Any = "default") -> Dict[str, Any]:
    body = {
        "commandType": "command",
        "command": command,
        "parameter": parameter,
    }
    return request_json("POST", f"/devices/{device_id}/commands", body)


def parse_color(value: str) -> str:
    named_colors = {
        "red": "255:0:0",
        "green": "0:255:0",
        "blue": "0:0:255",
        "white": "255:255:255",
        "warm": "255:180:90",
        "orange": "255:128:0",
        "yellow": "255:220:0",
        "pink": "255:64:160",
        "purple": "128:0:255",
        "cyan": "0:255:255",
    }
    lowered = value.lower()
    if lowered in named_colors:
        return named_colors[lowered]

    if value.startswith("#"):
        hex_value = value[1:]
        if len(hex_value) != 6:
            raise argparse.ArgumentTypeError("hex color must be #RRGGBB")
        try:
            channels = [int(hex_value[index : index + 2], 16) for index in (0, 2, 4)]
        except ValueError as exc:
            raise argparse.ArgumentTypeError("hex color must be #RRGGBB") from exc
        return ":".join(str(channel) for channel in channels)

    parts = value.replace(",", ":").split(":")
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("color must be #RRGGBB, R:G:B, or a name")

    try:
        channels = [int(part) for part in parts]
    except ValueError as exc:
        raise argparse.ArgumentTypeError("RGB channels must be numbers") from exc

    if any(channel < 0 or channel > 255 for channel in channels):
        raise argparse.ArgumentTypeError("RGB channels must be between 0 and 255")

    return ":".join(str(channel) for channel in channels)


def parse_range(name: str, minimum: int, maximum: int):
    def parser(value: str) -> int:
        try:
            parsed = int(value)
        except ValueError as exc:
            raise argparse.ArgumentTypeError(f"{name} must be a number") from exc
        if parsed < minimum or parsed > maximum:
            raise argparse.ArgumentTypeError(
                f"{name} must be between {minimum} and {maximum}"
            )
        return parsed

    return parser


def print_json(payload: Any) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def command_list(_: argparse.Namespace) -> None:
    for device in flatten_devices(get_devices()):
        marker = "light" if is_light_device(device) else "device"
        print(f"{marker:6} {format_device(device)}")


def command_lights(_: argparse.Namespace) -> None:
    for device in light_devices():
        print(format_device(device))


def command_status(args: argparse.Namespace) -> None:
    if args.all:
        for device_id, device_name in target_devices(args):
            print(f"# {device_name}")
            print_json(request_json("GET", f"/devices/{device_id}/status"))
    else:
        print_json(request_json("GET", f"/devices/{resolve_device_id(args.device)}/status"))


def command_simple(args: argparse.Namespace, command: str, parameter: Any = "default") -> None:
    for device_id, device_name in target_devices(args):
        result = send_command(device_id, command, parameter)
        print(f"{device_name}: {result.get('message', 'success')}")


def command_on(args: argparse.Namespace) -> None:
    command_simple(args, "turnOn")


def command_off(args: argparse.Namespace) -> None:
    command_simple(args, "turnOff")


def command_toggle(args: argparse.Namespace) -> None:
    command_simple(args, "toggle")


def command_brightness(args: argparse.Namespace) -> None:
    command_simple(args, "setBrightness", str(args.percent))


def command_color(args: argparse.Namespace) -> None:
    command_simple(args, "setColor", args.rgb)


def command_temperature(args: argparse.Namespace) -> None:
    command_simple(args, "setColorTemperature", str(args.kelvin))


def command_random(args: argparse.Namespace) -> None:
    devices = target_devices(args)
    for device_id, _ in devices:
        send_command(device_id, "turnOn")

    end_time = time.monotonic() + args.duration
    change_count = 0
    while time.monotonic() < end_time:
        rgb = ":".join(str(random.randint(0, 255)) for _ in range(3))
        for device_id, device_name in devices:
            send_command(device_id, "setColor", rgb)
            print(f"{device_name}: {rgb}", flush=True)
        change_count += 1

        remaining = end_time - time.monotonic()
        if remaining <= 0:
            break
        time.sleep(min(args.interval, remaining))

    print(f"Changed color {change_count} times.")


def command_raw(args: argparse.Namespace) -> None:
    command_simple(args, args.command, args.parameter)


def add_device_options(parser: argparse.ArgumentParser, include_all: bool = True) -> None:
    parser.add_argument(
        "-d",
        "--device",
        help=(
            "device ID or exact device name. Defaults to SWITCHBOT_LIGHT, or the only "
            "light-like device if exactly one is found."
        ),
    )
    if include_all:
        parser.add_argument("--all", action="store_true", help="target every light")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Control SwitchBot lights with the SwitchBot OpenAPI v1.1."
    )
    parser.add_argument("--env-file", help="path to .env file")
    subparsers = parser.add_subparsers(dest="action", required=True)

    list_parser = subparsers.add_parser("list", help="list devices")
    list_parser.set_defaults(func=command_list)

    lights_parser = subparsers.add_parser("lights", help="list light-like devices")
    lights_parser.set_defaults(func=command_lights)

    status_parser = subparsers.add_parser("status", help="show device status")
    add_device_options(status_parser)
    status_parser.set_defaults(func=command_status)

    on_parser = subparsers.add_parser("on", help="turn lights on")
    add_device_options(on_parser)
    on_parser.set_defaults(func=command_on)

    off_parser = subparsers.add_parser("off", help="turn lights off")
    add_device_options(off_parser)
    off_parser.set_defaults(func=command_off)

    toggle_parser = subparsers.add_parser("toggle", help="toggle lights")
    add_device_options(toggle_parser)
    toggle_parser.set_defaults(func=command_toggle)

    brightness_parser = subparsers.add_parser("brightness", help="set brightness")
    add_device_options(brightness_parser)
    brightness_parser.add_argument(
        "percent", type=parse_range("brightness", 1, 100), help="brightness, 1-100"
    )
    brightness_parser.set_defaults(func=command_brightness)

    color_parser = subparsers.add_parser("color", help="set RGB color")
    add_device_options(color_parser)
    color_parser.add_argument(
        "rgb",
        type=parse_color,
        help="color as #RRGGBB, R:G:B, R,G,B, or name like purple",
    )
    color_parser.set_defaults(func=command_color)

    temp_parser = subparsers.add_parser("temperature", help="set color temperature")
    add_device_options(temp_parser)
    temp_parser.add_argument(
        "kelvin",
        type=parse_range("color temperature", 2700, 6500),
        help="color temperature in Kelvin, 2700-6500",
    )
    temp_parser.set_defaults(func=command_temperature)

    random_parser = subparsers.add_parser("random", help="run random RGB colors")
    add_device_options(random_parser)
    random_parser.add_argument(
        "--interval",
        type=parse_range("interval", 1, 3600),
        default=5,
        help="seconds between changes, default: 5",
    )
    random_parser.add_argument(
        "--duration",
        type=parse_range("duration", 1, 86400),
        default=60,
        help="seconds to keep changing colors, default: 60",
    )
    random_parser.set_defaults(func=command_random)

    raw_parser = subparsers.add_parser("raw", help="send a raw command")
    add_device_options(raw_parser)
    raw_parser.add_argument("command", help="SwitchBot command name")
    raw_parser.add_argument("parameter", nargs="?", default="default")
    raw_parser.set_defaults(func=command_raw)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    load_config(args.env_file)
    try:
        args.func(args)
    except SwitchBotError as exc:
        print(f"switchbot_light.py: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
