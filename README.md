# Urusai (うるさい)

**Urusai** is a modernized fork of Jari Komppa's [SoLoud](https://github.com/jarikomppa/soloud) audio engine — easy to use, portable, C/C++ audio for games with modern CMake, refreshed multi-language bindings, and prebuilt GitHub Releases for Python, .NET/C#, Ruby, D, GameMaker, RPG Maker, and C/C++.

![SoLoud](https://raw.github.com/jarikomppa/soloud/master/soloud.png)

## What's Different in Urusai

- **Upstream bugfixes merged**: fixes for `Soloud::stopVoice_internal` segfault (#345), `WavStream` seeking & codec-union heap corruption (#336 / #405), `WavStream` FLAC/WAV/MP3 looping (#379), `deinit()` after failed `init()` (#404), `mixBus_internal` infinite loop (#343), `Wav` copy-ctor double-free (#375), ALSA mix-thread hang (#364), strict C++ `Filehack_fopen` (#341), and ARM64/ARM64EC builds (#377 / #397).
- **SDL3 backend (#402)** + `miniaudio` enabled by default (zero external OS audio SDKs required across Windows WASAPI, Linux PipeWire/Pulse/ALSA, and macOS CoreAudio).
- **RPG Maker / Ogg Vorbis `LOOPSTART` & `LOOPLENGTH`** comment parsing in `WavStream` for sample-accurate intro + loop playback.
- **Modern CMake 3.15–4.5+ build** at repo root (`liburusai` shared + `urusai_static` static + full C ABI compatible with `soloud_c.h`).
- **Modernized language glue & release packages**: Python 3 wheels, multi-RID .NET NuGet package (`.nupkg`), Ruby 3 (`Fiddle::Importer`) gem, D (DUB), C/C++ bundles, plus GameMaker (with compiled Windows DLL), RPG Maker, AutoIt, Beef, and BlitzMax in `urusai-glue.zip`.

## Installing Prebuilt Releases

Grab the latest prebuilt binaries and language packages directly from **[GitHub Releases](https://github.com/Ristellise/urusai/releases/latest)** (no PyPI/NuGet registry required):

### Python 3 (prebuilt wheels)
```bash
# Linux x64
uv pip install https://github.com/Ristellise/urusai/releases/latest/download/urusai-0.1.0-py3-none-linux_x86_64.whl

# Windows x64
uv pip install https://github.com/Ristellise/urusai/releases/latest/download/urusai-0.1.0-py3-none-win_amd64.whl

# macOS arm64 (check Releases page for exact macOS wheel filename)
uv pip install https://github.com/Ristellise/urusai/releases/latest/download/urusai-0.1.0-py3-none-macosx_26_0_arm64.whl
```
```python
import urusai

with urusai.Soloud() as sl, urusai.WavStream() as bgm:
    sl.init()
    bgm.load("theme.ogg")
    bgm.set_looping(True)
    sl.play(bgm)
```

### C# / .NET 8+ (NuGet `.nupkg` with bundled native runtimes)
Download `Urusai.0.1.0.nupkg` from [GitHub Releases](https://github.com/Ristellise/urusai/releases/latest) (bundles `linux-x64`, `win-x64`, and `osx-arm64` native libraries) and add it as a local NuGet source:
```bash
dotnet add package Urusai --source /path/to/downloaded/nupkg
```

### Ruby 3+ (`.gem` using `Fiddle::Importer`)
Download `urusai-0.1.0.gem` + your platform's native library (`liburusai.so` / `urusai.dll` / `liburusai.dylib`) from [GitHub Releases](https://github.com/Ristellise/urusai/releases/latest):
```bash
gem install ./urusai-0.1.0.gem
```

### C / C++ & Other Languages (D, RPG Maker, GameMaker, AutoIt, Beef, BlitzMax)
- Prebuilt native libraries + headers + glue: `urusai-linux-x64.tar.gz`, `urusai-windows-x64.zip`, `urusai-macos-arm64.tar.gz`
- All language glue files + compiled GameMaker DLL: `urusai-glue.zip`
- Build from source with CMake:
  ```bash
  cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
  cmake --build build --parallel
  ```

## License

Zlib/LibPng licensed — see [`LICENSE`](LICENSE). Originally created by Jari Komppa; original documentation at <https://solhsa.com/soloud/>.
