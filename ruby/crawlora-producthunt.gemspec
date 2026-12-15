require_relative "lib/crawlora/producthunt/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-producthunt"
  spec.version = Crawlora::Producthunt::VERSION
  spec.summary = "Product Hunt API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Product Hunt API. Access product discovery, launches, alternatives, makers, reviews, and category listings. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-producthunt", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-producthunt/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
