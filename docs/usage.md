# Product Hunt API endpoint reference and client usage

This reference lists all 11 public Product Hunt API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/producthunt`, `crawlora-producthunt`, and `crawlora-producthunt` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Product Hunt locally; Crawlora is independent from and not endorsed by Product Hunt or its owners.

The package tracks the public API contract revision `sha256:67b9b7fa51103bcbe7468ff1b50a3c318851041960e45b980376fb4cecc0bd83` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `producthunt`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `about` | `about` | `producthunt.about` | `GET /producthunt/product/{id}/about` | `id` (path, required) | Retrieve Product Hunt product about page |
| `alternatives` | `alternatives` | `producthunt.alternatives` | `GET /producthunt/product/{id}/alternatives` | `id` (path, required), `first` (query, optional), `cursor` (query, optional), `order` (query, optional), `tags` (query, optional) | Retrieve Product Hunt product alternatives |
| `category` | `category` | `producthunt.category` | `GET /producthunt/category/{slug}` | `slug` (path, required) | Retrieve Product Hunt category details |
| `categoryProducts` | `category_products` | `producthunt.category_products` | `GET /producthunt/category/{slug}/products` | `slug` (path, required), `cursor` (query, optional), `page_size` (query, optional), `featured_only` (query, optional), `order` (query, optional), `page` (query, optional), `tags` (query, optional) | Retrieve Product Hunt category products |
| `customers` | `customers` | `producthunt.customers` | `GET /producthunt/product/{id}/customers` | `id` (path, required), `order` (query, optional; values: `customers`, `latest_launch`), `page` (query, optional), `page_size` (query, optional) | Retrieve Product Hunt product customers |
| `launches` | `launches` | `producthunt.launches` | `GET /producthunt/product/{id}/launches` | `id` (path, required), `cursor` (query, optional), `order` (query, optional) | Retrieve Product Hunt product launches |
| `leaderboard` | `leaderboard` | `producthunt.leaderboard` | `GET /producthunt/leaderboard` | `scope` (query, optional; values: `daily`, `weekly`, `monthly`, `yearly`), `date` (query, optional), `year` (query, optional), `month` (query, optional), `day` (query, optional), `week` (query, optional), `featured` (query, optional), `order` (query, optional), `cursor` (query, optional) | Retrieve Product Hunt leaderboard |
| `makers` | `makers` | `producthunt.makers` | `GET /producthunt/product/{id}/makers` | `id` (path, required), `cursor` (query, optional) | Retrieve Product Hunt product makers |
| `product` | `product` | `producthunt.product` | `GET /producthunt/product/{id}` | `id` (path, required) | Retrieve Product Hunt product details |
| `reviews` | `reviews` | `producthunt.reviews` | `GET /producthunt/product/{id}/reviews` | `id` (path, required) | Retrieve Product Hunt product detailed reviews |
| `search` | `search` | `producthunt.search` | `GET /producthunt/search` | `query` (query, required), `type` (query, optional; values: `product`, `user`, `launch`), `page` (query, optional), `featured` (query, optional), `topics` (query, optional) | Search for products, users, or launches on Product Hunt |

## Client forms

- JavaScript: import `ProductHuntClient` (also exported as `Client`) from `@crawlora-org/producthunt`; use `new ProductHuntClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ProductHuntClient` (also exported as `Client`) from `crawlora_producthunt`; use `with ProductHuntClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncProductHuntClient`, used with `async with` and `await`.
- Rust: add `crawlora-producthunt` with Cargo; import `Client` and the generated operation parameter struct, then call `client.producthunt.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
