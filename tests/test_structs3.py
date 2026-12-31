'''
Integration and conditional-dependency tests for specific telemetry structures.

These tests verify Assetto Corsa UDP handshake packet construction and socket
messages, Gran Turismo 7 Salsa20 nonce/decryption behavior, and the required
optional dependencies for GT7 and iRacing decoding.
'''


from __future__ import annotations

import struct
import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from src.RaceTelemetry.config import TelemetryConfig
from src.RaceTelemetry.data_structures import AC_UDP_struct, GT7_struct
from src.RaceTelemetry.decoders import IracingDynamicDecoder


class TestACUDPHandshake:
    def test_handshaker_uses_default_and_custom_values(self):
        default = AC_UDP_struct.handshaker(operationID=2)
        assert (default.identifier, default.version, default.operationId) == (1, 1, 2)

        custom = AC_UDP_struct.handshaker(operationID=3, identifier=42, version=7)
        assert (custom.identifier, custom.version, custom.operationId) == (42, 7, 3)

    def test_start_handshake_sends_handshake_and_subscriptions(self):
        sock = Mock()
        destination = ("127.0.0.1", 9996)

        AC_UDP_struct.startHandShake(sock, destination)

        assert sock.sendto.call_count == 3
        messages = [
            AC_UDP_struct.handshaker.from_buffer_copy(call.args[0])
            for call in sock.sendto.call_args_list
        ]
        assert all(call.args[1] == destination for call in sock.sendto.call_args_list)
        assert [
            (message.identifier, message.version, message.operationId)
            for message in messages
        ] == [(1, 1, 0), (1, 1, 1), (1, 1, 2)]

    def test_end_handshake_sends_dismiss_operation(self):
        sock = Mock()
        destination = ("127.0.0.1", 9996)

        AC_UDP_struct.endHandShake(sock, destination)

        sock.sendto.assert_called_once()
        payload, sent_destination = sock.sendto.call_args.args
        message = AC_UDP_struct.handshaker.from_buffer_copy(payload)
        assert sent_destination == destination
        assert (message.identifier, message.version, message.operationId) == (1, 1, 3)


@pytest.mark.parametrize(
    ("packet_size", "xor_value"),
    [
        (296, 0xDEADBEAF),
        (316, 0xDEADBEEF),
        (344, 0x55FABB4F),
        (368, 0xDEADBEEF),
        (300, 0),
    ],
)
def test_gt7_decrypt_data_uses_packet_version_nonce(monkeypatch, packet_size, xor_value):
    iv1 = 0x12345678
    raw = bytearray(packet_size)
    struct.pack_into("<I", raw, 0x40, iv1)
    raw = bytes(raw)

    cipher = Mock()
    cipher.decrypt.return_value = b"decrypted"
    salsa20 = SimpleNamespace(new=Mock(return_value=cipher))
    monkeypatch.setattr(GT7_struct, "s20", salsa20)

    result = GT7_struct.decrypt_data(raw)

    expected_nonce = struct.pack("<II", iv1 ^ xor_value, iv1)
    salsa20.new.assert_called_once_with(
        key=b"Simulator Interface Packet GT7 ver 0.0"[:32],
        nonce=expected_nonce,
    )
    cipher.decrypt.assert_called_once_with(raw)
    assert result == b"decrypted"


def test_gt7_decrypt_data_reports_missing_crypto_dependency(monkeypatch):
    monkeypatch.setattr(GT7_struct, "s20", None)

    with pytest.raises(ImportError, match="pycryptodome"):
        GT7_struct.decrypt_data(b"")


def test_iracing_decoder_requires_yaml_dependency():
    decoder = IracingDynamicDecoder(TelemetryConfig())
    assert decoder is not None


def test_gt7_decrypt_requires_pycryptodome():
    raw = bytes(296)
    decrypted = GT7_struct.decrypt_data(raw)
    assert isinstance(decrypted, bytes)
    assert len(decrypted) == len(raw)