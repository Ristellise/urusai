cmake_minimum_required(VERSION 3.15)
project(urusai VERSION 0.1.0 LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

# ---------------------------------------------------------------------------
# Build & backend options
# ---------------------------------------------------------------------------
option(URUSAI_BUILD_SHARED "Build shared library (liburusai / urusai.dll) with C API" ON)
option(URUSAI_BUILD_STATIC "Build static library (urusai_static)" ON)
option(URUSAI_BUILD_C_API "Include C API (soloud_c.cpp)" ON)
option(URUSAI_BUILD_TESTS "Build C++ smoke test executable" OFF)
option(URUSAI_BUILD_GAMEMAKER "Build GameMaker wrapper DLL (Windows only)" OFF)
option(URUSAI_INSTALL_PYTHON_EXT "Install shared library into Python package layout" OFF)

# Backends (miniaudio + null + nosound enabled by default: zero external deps)
option(URUSAI_BACKEND_MINIAUDIO "Enable miniaudio backend (WASAPI/CoreAudio/PipeWire/Pulse/ALSA)" ON)
option(URUSAI_BACKEND_NULL "Enable null backend (headless/manual mixing)" ON)
option(URUSAI_BACKEND_NOSOUND "Enable nosound timed backend" ON)
option(URUSAI_BACKEND_SDL2 "Enable dynamic SDL2 backend" OFF)
option(URUSAI_BACKEND_SDL3 "Enable dynamic SDL3 backend" OFF)
option(URUSAI_BACKEND_ALSA "Enable Linux ALSA backend" OFF)
option(URUSAI_BACKEND_WINMM "Enable Windows WinMM backend" OFF)
option(URUSAI_BACKEND_WASAPI "Enable Windows WASAPI backend" OFF)
option(URUSAI_BACKEND_COREAUDIO "Enable macOS CoreAudio backend" OFF)
option(URUSAI_BACKEND_OPENAL "Enable dynamic OpenAL backend" OFF)

# ---------------------------------------------------------------------------
# Source lists
# ---------------------------------------------------------------------------
set(URUSAI_CORE_SOURCES
    src/core/soloud.cpp
    src/core/soloud_audiosource.cpp
    src/core/soloud_bus.cpp
    src/core/soloud_core_3d.cpp
    src/core/soloud_core_basicops.cpp
    src/core/soloud_core_faderops.cpp
    src/core/soloud_core_filterops.cpp
    src/core/soloud_core_getters.cpp
    src/core/soloud_core_setters.cpp
    src/core/soloud_core_voicegroup.cpp
    src/core/soloud_core_voiceops.cpp
    src/core/soloud_fader.cpp
    src/core/soloud_fft.cpp
    src/core/soloud_fft_lut.cpp
    src/core/soloud_file.cpp
    src/core/soloud_filter.cpp
    src/core/soloud_misc.cpp
    src/core/soloud_queue.cpp
    src/core/soloud_thread.cpp
)

set(URUSAI_AUDIOSOURCE_SOURCES
    src/audiosource/ay/chipplayer.cpp
    src/audiosource/ay/sndbuffer.cpp
    src/audiosource/ay/sndchip.cpp
    src/audiosource/ay/sndrender.cpp
    src/audiosource/ay/soloud_ay.cpp
    src/audiosource/monotone/soloud_monotone.cpp
    src/audiosource/noise/soloud_noise.cpp
    src/audiosource/openmpt/soloud_openmpt.cpp
    src/audiosource/openmpt/soloud_openmpt_dll.c
    src/audiosource/sfxr/soloud_sfxr.cpp
    src/audiosource/speech/darray.cpp
    src/audiosource/speech/klatt.cpp
    src/audiosource/speech/resonator.cpp
    src/audiosource/speech/soloud_speech.cpp
    src/audiosource/speech/tts.cpp
    src/audiosource/tedsid/sid.cpp
    src/audiosource/tedsid/soloud_tedsid.cpp
    src/audiosource/tedsid/ted.cpp
    src/audiosource/vic/soloud_vic.cpp
    src/audiosource/vizsn/soloud_vizsn.cpp
    src/audiosource/wav/dr_impl.cpp
    src/audiosource/wav/soloud_wav.cpp
    src/audiosource/wav/soloud_wavstream.cpp
    src/audiosource/wav/stb_vorbis.c
)

set(URUSAI_FILTER_SOURCES
    src/filter/soloud_bassboostfilter.cpp
    src/filter/soloud_biquadresonantfilter.cpp
    src/filter/soloud_dcremovalfilter.cpp
    src/filter/soloud_duckfilter.cpp
    src/filter/soloud_echofilter.cpp
    src/filter/soloud_eqfilter.cpp
    src/filter/soloud_fftfilter.cpp
    src/filter/soloud_flangerfilter.cpp
    src/filter/soloud_freeverbfilter.cpp
    src/filter/soloud_lofifilter.cpp
    src/filter/soloud_robotizefilter.cpp
    src/filter/soloud_waveshaperfilter.cpp
)

set(URUSAI_BACKEND_SOURCES "")
set(URUSAI_BACKEND_DEFS "")
set(URUSAI_BACKEND_LIBS "")

if(URUSAI_BACKEND_MINIAUDIO)
    list(APPEND URUSAI_BACKEND_SOURCES src/backend/miniaudio/soloud_miniaudio.cpp)
    list(APPEND URUSAI_BACKEND_DEFS WITH_MINIAUDIO)
    if(APPLE)
        list(APPEND URUSAI_BACKEND_LIBS "-framework CoreFoundation" "-framework CoreAudio" "-framework AudioToolbox")
    elseif(UNIX AND NOT ANDROID)
        find_package(Threads REQUIRED)
        list(APPEND URUSAI_BACKEND_LIBS Threads::Threads ${CMAKE_DL_LIBS} m)
    endif()
endif()

if(URUSAI_BACKEND_NULL)
    list(APPEND URUSAI_BACKEND_SOURCES src/backend/null/soloud_null.cpp)
    list(APPEND URUSAI_BACKEND_DEFS WITH_NULL)
endif()

if(URUSAI_BACKEND_NOSOUND)
    list(APPEND URUSAI_BACKEND_SOURCES src/backend/nosound/soloud_nosound.cpp)
    list(APPEND URUSAI_BACKEND_DEFS WITH_NOSOUND)
endif()

if(URUSAI_BACKEND_SDL2)
    list(APPEND URUSAI_BACKEND_SOURCES
        src/backend/sdl/soloud_sdl2.cpp
        src/backend/sdl/soloud_sdl2_dll.c
    )
    list(APPEND URUSAI_BACKEND_DEFS WITH_SDL2)
    if(UNIX AND NOT APPLE)
        list(APPEND URUSAI_BACKEND_LIBS ${CMAKE_DL_LIBS})
    endif()
endif()

if(URUSAI_BACKEND_SDL3)
    list(APPEND URUSAI_BACKEND_SOURCES
        src/backend/sdl/soloud_sdl3.cpp
        src/backend/sdl/soloud_sdl3_dll.c
    )
    list(APPEND URUSAI_BACKEND_DEFS WITH_SDL3)
    if(UNIX AND NOT APPLE)
        list(APPEND URUSAI_BACKEND_LIBS ${CMAKE_DL_LIBS})
    endif()
endif()

if(URUSAI_BACKEND_ALSA AND UNIX AND NOT APPLE)
    find_package(ALSA REQUIRED)
    list(APPEND URUSAI_BACKEND_SOURCES src/backend/alsa/soloud_alsa.cpp)
    list(APPEND URUSAI_BACKEND_DEFS WITH_ALSA)
    list(APPEND URUSAI_BACKEND_LIBS ALSA::ALSA)
endif()

if(URUSAI_BACKEND_WINMM AND WIN32)
    list(APPEND URUSAI_BACKEND_SOURCES src/backend/winmm/soloud_winmm.cpp)
    list(APPEND URUSAI_BACKEND_DEFS WITH_WINMM)
    list(APPEND URUSAI_BACKEND_LIBS winmm)
endif()

if(URUSAI_BACKEND_WASAPI AND WIN32)
    list(APPEND URUSAI_BACKEND_SOURCES src/backend/wasapi/soloud_wasapi.cpp)
    list(APPEND URUSAI_BACKEND_DEFS WITH_WASAPI)
    list(APPEND URUSAI_BACKEND_LIBS ole32)
endif()

if(URUSAI_BACKEND_COREAUDIO AND APPLE)
    list(APPEND URUSAI_BACKEND_SOURCES src/backend/coreaudio/soloud_coreaudio.cpp)
    list(APPEND URUSAI_BACKEND_DEFS WITH_COREAUDIO)
    list(APPEND URUSAI_BACKEND_LIBS "-framework AudioToolbox" "-framework CoreAudio")
endif()

if(URUSAI_BACKEND_OPENAL)
    list(APPEND URUSAI_BACKEND_SOURCES
        src/backend/openal/soloud_openal.cpp
        src/backend/openal/soloud_openal_dll.c
    )
    list(APPEND URUSAI_BACKEND_DEFS WITH_OPENAL)
endif()

set(URUSAI_ALL_SOURCES
    ${URUSAI_CORE_SOURCES}
    ${URUSAI_AUDIOSOURCE_SOURCES}
    ${URUSAI_FILTER_SOURCES}
    ${URUSAI_BACKEND_SOURCES}
)

if(URUSAI_BUILD_C_API)
    list(APPEND URUSAI_ALL_SOURCES src/c_api/soloud_c.cpp)
endif()

# Shared object library avoids compiling sources twice when both static & shared are ON
add_library(urusai_obj OBJECT ${URUSAI_ALL_SOURCES})
target_include_directories(urusai_obj PUBLIC
    $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
    $<INSTALL_INTERFACE:include>
)
target_compile_definitions(urusai_obj PRIVATE ${URUSAI_BACKEND_DEFS})
if(MSVC)
    target_compile_definitions(urusai_obj PRIVATE _CRT_SECURE_NO_WARNINGS)
    target_compile_options(urusai_obj PRIVATE /W2)
else()
    target_compile_options(urusai_obj PRIVATE -Wno-deprecated-declarations -Wno-multichar)
endif()
if(UNIX AND NOT APPLE)
    find_package(Threads REQUIRED)
    list(APPEND URUSAI_BACKEND_LIBS Threads::Threads ${CMAKE_DL_LIBS} m)
endif()

if(URUSAI_BUILD_STATIC)
    add_library(urusai_static STATIC $<TARGET_OBJECTS:urusai_obj>)
    target_include_directories(urusai_static PUBLIC
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
        $<INSTALL_INTERFACE:include>
    )
    target_link_libraries(urusai_static PUBLIC ${URUSAI_BACKEND_LIBS})
    add_library(urusai::static ALIAS urusai_static)
endif()

if(URUSAI_BUILD_SHARED)
    set(URUSAI_SHARED_EXTRA "")
    if(WIN32 AND URUSAI_BUILD_C_API)
        list(APPEND URUSAI_SHARED_EXTRA src/c_api/soloud.def)
    endif()
    add_library(urusai SHARED $<TARGET_OBJECTS:urusai_obj> ${URUSAI_SHARED_EXTRA})
    set_target_properties(urusai PROPERTIES
        OUTPUT_NAME "urusai"
        WINDOWS_EXPORT_ALL_SYMBOLS ON
    )
    target_include_directories(urusai PUBLIC
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
        $<INSTALL_INTERFACE:include>
    )
    target_link_libraries(urusai PRIVATE ${URUSAI_BACKEND_LIBS})
    add_library(urusai::urusai ALIAS urusai)
    add_library(soloud::soloud ALIAS urusai)
endif()

# ---------------------------------------------------------------------------
# Install rules (Python wheel mode vs standard C/C++ prefix install)
# ---------------------------------------------------------------------------
if(URUSAI_INSTALL_PYTHON_EXT)
    if(URUSAI_BUILD_SHARED)
        install(TARGETS urusai
            LIBRARY DESTINATION urusai/_lib
            RUNTIME DESTINATION urusai/_lib
        )
    endif()
else()
    include(GNUInstallDirs)
    if(URUSAI_BUILD_SHARED)
        install(TARGETS urusai
            LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
            ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
            RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
        )
    endif()
    if(URUSAI_BUILD_STATIC)
        install(TARGETS urusai_static
            ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
        )
    endif()
    install(DIRECTORY include/ DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}/urusai)
endif()

if(URUSAI_BUILD_GAMEMAKER AND WIN32)
    add_library(soloud_gamemaker_dll SHARED
        glue/gamemaker/soloud_gamemaker_dll.c
        glue/gamemaker/soloud_gamemaker_dll.def
    )
    set_target_properties(soloud_gamemaker_dll PROPERTIES OUTPUT_NAME "soloud_gamemaker_dll")
    if(NOT URUSAI_INSTALL_PYTHON_EXT)
        install(TARGETS soloud_gamemaker_dll RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR})
    endif()
endif()

# ---------------------------------------------------------------------------
# Optional C++ smoke test
# ---------------------------------------------------------------------------
if(URUSAI_BUILD_TESTS AND URUSAI_BUILD_STATIC)
    enable_testing()
    add_executable(urusai_smoke tests/smoke_test.cpp)
    target_link_libraries(urusai_smoke PRIVATE urusai_static)
    add_test(NAME urusai_smoke COMMAND urusai_smoke)
endif()
