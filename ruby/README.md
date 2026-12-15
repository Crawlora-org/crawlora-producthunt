# Crawlora Product Hunt API client for Ruby (`crawlora-producthunt`)

This Ruby gem calls Crawlora's hosted Product Hunt API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering product discovery, launches, alternatives, makers, reviews, and category listings; it does not call or scrape Product Hunt directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-pricing)

## Install

```ruby
gem "crawlora-producthunt"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/producthunt"

client = Crawlora::Producthunt::Client.new
result = client.request("producthunt-search", JSON.parse("{\"query\": \"Notion\", \"type\": \"product\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 11 API operations.

```ruby
client = Crawlora::Producthunt::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Product Hunt API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/producthunt/category/{slug}` | `producthunt-category` | Retrieve Product Hunt category details |
| `GET` | `/producthunt/category/{slug}/products` | `producthunt-category-products` | Retrieve Product Hunt category products |
| `GET` | `/producthunt/leaderboard` | `producthunt-leaderboard` | Retrieve Product Hunt leaderboard |
| `GET` | `/producthunt/product/{id}` | `producthunt-product` | Retrieve Product Hunt product details |
| `GET` | `/producthunt/product/{id}/about` | `producthunt-about` | Retrieve Product Hunt product about page |
| `GET` | `/producthunt/product/{id}/alternatives` | `producthunt-alternatives` | Retrieve Product Hunt product alternatives |
| `GET` | `/producthunt/product/{id}/customers` | `producthunt-customers` | Retrieve Product Hunt product customers |
| `GET` | `/producthunt/product/{id}/launches` | `producthunt-launches` | Retrieve Product Hunt product launches |
| `GET` | `/producthunt/product/{id}/makers` | `producthunt-makers` | Retrieve Product Hunt product makers |
| `GET` | `/producthunt/product/{id}/reviews` | `producthunt-reviews` | Retrieve Product Hunt product detailed reviews |
| `GET` | `/producthunt/search` | `producthunt-search` | Search for products, users, or launches on Product Hunt |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-producthunt) for account setup, the API operation reference, and release history.
