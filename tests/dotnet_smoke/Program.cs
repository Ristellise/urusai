using System;
using SoLoud;

using var sl = new Soloud();
int rc = sl.init(Soloud.CLIP_ROUNDOFF, Soloud.NULLDRIVER, 44100, 512, 2);
if (rc != 0)
    throw new Exception($"Soloud.init failed: {rc}");

uint ver = sl.getVersion();
if (ver == 0)
    throw new Exception("Unexpected version 0");

using var bus = new Bus();
uint bh = sl.play(bus);
if (sl.isValidVoiceHandle(bh) == 0)
    throw new Exception("Invalid bus voice handle");

using var sfx = new Sfxr();
sfx.loadPreset(Sfxr.COIN, 42);
uint vh = bus.play(sfx, 0.5f);
if (sl.isValidVoiceHandle(vh) == 0)
    throw new Exception("Invalid sfx voice handle");

sl.setRelativePlaySpeed(vh, 1.25f);
sl.stop(vh);
sl.deinit();

Console.WriteLine($"urusai .NET smoke test passed (version={ver})");
