"""Run the protocol unit tests (tools/test_protocol.py) under the package import path for coverage."""

from __future__ import annotations

import importlib

from custom_components.godaikin import cloud, protocol

_suite = importlib.import_module("tools.test_protocol")
_suite.p = protocol
_suite.cloud = cloud

test_crypto_roundtrip = _suite.test_crypto_roundtrip
test_known_vector = _suite.test_known_vector
test_frames = _suite.test_frames
test_reply_parsing = _suite.test_reply_parsing
test_discovery_parse = _suite.test_discovery_parse
test_value_maps = _suite.test_value_maps
test_cloud_parsing = _suite.test_cloud_parsing


def test_five_speed_cloud_readback() -> None:
    table = protocol.FAN_TABLE_5
    for code, extension, mode in [
        (2, 0, "low"),
        (2, 1, "medium_low"),
        (8, 0, "high"),
        (8, 1, "medium_high"),
    ]:
        local = {"Set_Fan": code}
        cloud = {**local, "Set_FanExtend": extension}
        assert protocol.fan_level_from_state(local, table, cloud) == mode
        assert protocol.fan_level_from_state(local, table) is None
        assert protocol.fan_level_from_state(local, table, {**cloud, "Set_Fan": 4}) is None

    assert protocol.fan_level_from_state({"Set_Fan": 4}, table) == "medium"
    assert protocol.fan_level_from_state({"Set_Fan": 128}, table) == "auto"
    assert (
        protocol.fan_level_from_state(
            {"Set_Fan": 8, "Set_FanExtend": 0}, table, {"Set_Fan": 8, "Set_FanExtend": 1}
        )
        == "high"
    )
