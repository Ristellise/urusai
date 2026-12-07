#include <cassert>
#include <cmath>
#include <cstdio>
#include <vector>

#include "soloud.h"
#include "soloud_bus.h"
#include "soloud_wav.h"
#include "soloud_wavstream.h"

int main()
{
    // 1. Issue #404 & PR #345: deinit / destructor after uninitialized or failed init must not crash
    {
        SoLoud::Soloud s;
        s.deinit();
    }

    // 2. Initialize NULLDRIVER for deterministic headless mixing tests
    SoLoud::Soloud soloud;
    SoLoud::result res = soloud.init(
        SoLoud::Soloud::CLIP_ROUNDOFF,
        SoLoud::Soloud::NULLDRIVER,
        44100,
        512,
        2
    );
    assert(res == SoLoud::SO_NO_ERROR);

    // 3. Play a synthesized sine wave through a Bus with pitch shift & fade
    const unsigned int sampleCount = 4410;
    std::vector<float> sine(sampleCount);
    for (unsigned int i = 0; i < sampleCount; ++i)
    {
        sine[i] = std::sin(2.0f * 3.14159265f * 440.0f * static_cast<float>(i) / 44100.0f);
    }

    SoLoud::Wav wav;
    res = wav.loadRawWave(sine.data(), sampleCount, 44100.0f, 1, true, false);
    assert(res == SoLoud::SO_NO_ERROR);
    wav.setLooping(true);

    SoLoud::Bus bus;
    SoLoud::handle bh = soloud.play(bus);
    assert(soloud.isValidVoiceHandle(bh));

    SoLoud::handle vh = bus.play(wav, 0.8f);
    assert(soloud.isValidVoiceHandle(vh));
    soloud.setRelativePlaySpeed(vh, 1.25f);

    std::vector<float> mixBuf(512 * 2, 0.0f);
    soloud.mix(mixBuf.data(), 512);

    float energy = 0.0f;
    for (float s : mixBuf)
        energy += s * s;
    assert(energy > 0.01f);

    soloud.stop(vh);
    soloud.deinit();
    std::printf("urusai C++ smoke test passed (mix energy=%.3f)\n", energy);
    return 0;
}
