Gem::Specification.new do |s|
  s.name        = "urusai"
  s.version     = "0.1.0"
  s.summary     = "Urusai — modernized SoLoud audio engine bindings for Ruby 3 (Fiddle)"
  s.description = "Cross-platform Fiddle::Importer Ruby bindings for Urusai (modernized fork of Jari Komppa's SoLoud)."
  s.authors     = ["Ristellise", "Jari Komppa"]
  s.homepage    = "https://github.com/Ristellise/urusai"
  s.license     = "Zlib"
  s.files       = ["lib/urusai.rb", "lib/urusai/soloud.rb"]
  s.require_paths = ["lib"]
  s.required_ruby_version = ">= 3.0"
end
