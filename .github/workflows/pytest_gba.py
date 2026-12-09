
import pytest

from gba_samples import (
    find_audio_markers,
    convert_sample,
)


def test_find_audio_markers():
    rom_data = (
        b"\x00\x00"
        + b"M4A "
        + b"\x00\x00"
        + b"M4A "
    )

    markers = find_audio_markers(rom_data)

    assert markers == [2, 8]


def test_find_audio_markers_no_markers():
    rom_data = b"\x00\x01\x02\x03"

    markers = find_audio_markers(rom_data)

    assert markers == []


def test_convert_unsigned_8bit_sample():
    raw_data = bytes([0, 128, 255])

    result = convert_sample(
        raw_data,
        bits=8,
        signed=False
    )

    assert result == raw_data


def test_convert_signed_8bit_sample():
    raw_data = bytes([0, 127, 128, 255])

    result = convert_sample(
        raw_data,
        bits=8,
        signed=True
    )

    assert result == bytes([128, 255, 0, 127])


def test_convert_invalid_16bit_sample():
    raw_data = b"\x01"

    with pytest.raises(ValueError):
        convert_sample(
            raw_data,
            bits=16,
            signed=True
        )


def test_convert_unsupported_bit_depth():
    with pytest.raises(ValueError):
        convert_sample(
            b"\x00",
            bits=32,
            signed=False
        )
