"""Python bindings smoke test for urusai (headless NULLDRIVER)."""

from __future__ import annotations

import io
import math
import struct
import wave

import urusai


def _make_wav_bytes(freq: float = 440.0, duration_s: float = 0.25, sr: int = 44100) -> bytes:
    n = int(sr * duration_s)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        frames = bytearray()
        for i in range(n):
            val = int(16000 * math.sin(2.0 * math.pi * freq * i / sr))
            frames.extend(struct.pack("<h", val))
        wf.writeframes(bytes(frames))
    return buf.getvalue()


def main() -> None:
    wav_bytes = _make_wav_bytes()

    with urusai.Soloud() as sl:
        rc = sl.init(urusai.Soloud.CLIP_ROUNDOFF, urusai.Soloud.NULLDRIVER, 44100, 512, 2)
        assert rc == 0, f"Soloud.init failed: {rc}"
        assert sl.get_version() > 0

        with urusai.Bus() as bus, urusai.Wav() as wav, urusai.WavStream() as stream:
            rc = wav.load_mem(wav_bytes, len(wav_bytes), True, False)
            assert rc == 0, f"Wav.load_mem failed: {rc}"
            assert wav.get_length() > 0.2

            rc = stream.load_mem(wav_bytes, len(wav_bytes), True, False)
            assert rc == 0, f"WavStream.load_mem failed: {rc}"
            stream.set_looping(True)

            bh = sl.play(bus)
            assert sl.is_valid_voice_handle(bh)

            vh = bus.play(stream, 0.75)
            assert sl.is_valid_voice_handle(vh)
            sl.set_relative_play_speed(vh, 1.2)

            # Test WavStream seeking on WAV codec (PR #336 / Issue #405 fix!)
            rc = sl.seek(vh, 0.1)
            assert rc == 0, f"WavStream seek failed: {rc}"
            pos = sl.get_stream_position(vh)
            assert 0.05 <= pos <= 0.15, f"unexpected seek pos: {pos}"

            # Double-close safety
            wav.close()
            wav.close()

        sl.deinit()

    print("urusai Python smoke test passed!")


if __name__ == "__main__":
    main()
