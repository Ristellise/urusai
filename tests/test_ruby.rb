# frozen_string_literal: true

require_relative "../glue/soloud"

sl = SoLoud::Soloud.new
rc = sl.init(SoLoud::Soloud::CLIP_ROUNDOFF, SoLoud::Soloud::NULLDRIVER, 44100, 512, 2)
raise "Soloud.init failed: #{rc}" unless rc == 0

ver = sl.get_version
raise "Unexpected version 0" unless ver > 0

bus = SoLoud::Bus.new
bh = sl.play(bus)
raise "Invalid bus handle" if sl.is_valid_voice_handle(bh) == 0

sfx = SoLoud::Sfxr.new
sfx.load_preset(SoLoud::Sfxr::COIN, 42)
vh = bus.play(sfx, 0.5)
raise "Invalid sfx handle" if sl.is_valid_voice_handle(vh) == 0

sl.set_relative_play_speed(vh, 1.25)
sl.stop(vh)
sl.deinit
sfx.destroy
bus.destroy
sl.destroy

puts "urusai Ruby smoke test passed (version=#{ver})"
