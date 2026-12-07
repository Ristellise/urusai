# Urusai (うるさい)

**Urusai** is a modernized fork of Jari Komppa's [SoLoud](https://github.com/jarikomppa/soloud) audio engine — easy to use, portable, C/C++ audio for games with first-class CMake, Python 3 wheels, and refreshed language bindings.

![SoLoud](https://raw.github.com/jarikomppa/soloud/master/soloud.png)

## What's Different in Urusai

- **Upstream bugfixes merged**: fixes for `Soloud::stopVoice_internal` segfault (#345), `WavStream` seeking & codec-union heap corruption (#336 / #405), `WavStream` FLAC/WAV/MP3 looping (#379), `deinit()` after failed `init()` (#404), `mixBus_internal` infinite loop (#343), `Wav` copy-ctor double-free (#375), ALSA mix-thread hang (#364), strict C++ `Filehack_fopen` (#341), and ARM64/ARM64EC builds (#377 / #397).
- **SDL3 backend (#402)** + `miniaudio` enabled by default (zero external OS audio SDKs required across Windows WASAPI, Linux PipeWire/Pulse/ALSA, and macOS CoreAudio).
- **RPG Maker / Ogg Vorbis `LOOPSTART` & `LOOPLENGTH`** comment parsing in `WavStream` for sample-accurate intro + loop playback.
- **Modern CMake 3.15–4.5+ build** at repo root (`liburusai` shared + `urusai_static` static + full C ABI compatible with `soloud_c.h`).
- **Modernized language glue (`glue/`)**: Python 3 (`ctypes` with `bytes`/`memoryview` `load_mem`, nullable handles, double-free guards), Ruby 3 (`Fiddle::Importer`), C#/.NET (`[DllImport("urusai")]`), plus AutoIt, Beef, BlitzMax, D, GameMaker, and RPG Maker.
- **Prebuilt cross-platform releases & Python wheels** (`win_amd64`, `linux_x86_64`, `macos_arm64`) built automatically via GitHub Actions.

## Quick Start

### Python
```bash
pip install urusai   # or download a wheel from GitHub Releases
```
```python
import urusai

with urusai.Soloud() as sl, urusai.WavStream() as bgm:
    sl.init()
    bgm.load("theme.ogg")
    bgm.set_looping(True)
    sl.play(bgm)
```

### C / C++ (CMake)
```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
```

## License

Zlib/LibPng licensed — see [`LICENSE`](LICENSE). Originally created by Jari Komppa; original documentation at <https://solhsa.com/soloud/>.
