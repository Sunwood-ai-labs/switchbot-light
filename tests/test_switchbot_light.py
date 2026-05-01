from __future__ import annotations

import argparse
import importlib.util
import os
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "switchbot_light.py"

spec = importlib.util.spec_from_file_location("switchbot_light", SCRIPT)
assert spec and spec.loader
switchbot_light = importlib.util.module_from_spec(spec)
spec.loader.exec_module(switchbot_light)


def test_parse_color_accepts_hex() -> None:
    assert switchbot_light.parse_color("#ff8800") == "255:136:0"


def test_parse_color_accepts_named_color() -> None:
    assert switchbot_light.parse_color("purple") == "128:0:255"


def test_parse_color_accepts_comma_rgb() -> None:
    assert switchbot_light.parse_color("12,34,56") == "12:34:56"


def test_parse_color_rejects_invalid_rgb() -> None:
    with pytest.raises(argparse.ArgumentTypeError):
        switchbot_light.parse_color("300:0:0")


def test_parse_range_bounds() -> None:
    parser = switchbot_light.parse_range("brightness", 1, 100)
    assert parser("60") == 60
    with pytest.raises(argparse.ArgumentTypeError):
        parser("0")


def test_flatten_devices_includes_infrared_remotes() -> None:
    payload = {
        "body": {
            "deviceList": [{"deviceId": "a", "deviceType": "Color Bulb"}],
            "infraredRemoteList": [{"deviceId": "b", "remoteType": "Light"}],
        }
    }

    devices = switchbot_light.flatten_devices(payload)

    assert [device["deviceId"] for device in devices] == ["a", "b"]
    assert devices[1]["isInfraredRemote"] is True


def test_candidate_env_files_prefers_explicit_path() -> None:
    paths = switchbot_light.candidate_env_files("~/custom.env")
    assert paths == [Path("~/custom.env").expanduser()]


def test_candidate_env_files_uses_env_variable(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SWITCHBOT_ENV_FILE", "/tmp/switchbot.env")
    paths = switchbot_light.candidate_env_files(None)
    assert paths == [Path("/tmp/switchbot.env")]


def test_candidate_env_files_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SWITCHBOT_ENV_FILE", raising=False)
    paths = switchbot_light.candidate_env_files(None)
    assert paths[0] == Path.cwd() / ".env"
    assert paths[1] == Path.home() / ".config" / "switchbot-light" / ".env"


def test_no_real_credentials_in_repository_files() -> None:
    needles = [
        os.environ.get("SWITCHBOT_TOKEN", "token-not-set"),
        os.environ.get("SWITCHBOT_SECRET", "secret-not-set"),
    ]
    public_files = [
        ROOT / ".env.example",
        ROOT / "README.md",
        ROOT / "README.ja.md",
        ROOT / "SKILL.md",
    ]

    for path in public_files:
        text = path.read_text(encoding="utf-8")
        for needle in needles:
            if needle and needle not in {"token-not-set", "secret-not-set"}:
                assert needle not in text
