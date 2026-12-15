# Crawlora Product Hunt JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| producthunt | `producthunt.category` | `producthunt-category` | `GET /producthunt/category/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `ProducthuntCategoryResponse` |  |
| producthunt | `producthunt.categoryProducts` | `producthunt-category-products` | `GET /producthunt/category/{slug}/products` | `slug` (path string required)<br>`cursor` (query string)<br>`page_size` (query number)<br>`featured_only` (query boolean)<br>`order` (query string)<br>`page` (query number)<br>`tags` (query string) | `ApiKeyAuth` | `ProducthuntCategoryProductsResponse` |  |
| producthunt | `producthunt.leaderboard` | `producthunt-leaderboard` | `GET /producthunt/leaderboard` | `scope` (query "daily" \| "weekly" \| "monthly" \| "yearly")<br>`date` (query string)<br>`year` (query number)<br>`month` (query number)<br>`day` (query number)<br>`week` (query number)<br>`featured` (query boolean)<br>`order` (query string)<br>`cursor` (query string) | `ApiKeyAuth` | `ProducthuntLeaderboardResponse` |  |
| producthunt | `producthunt.product` | `producthunt-product` | `GET /producthunt/product/{id}` | `id` (path string required) | `ApiKeyAuth` | `ProducthuntProductResponse` |  |
| producthunt | `producthunt.about` | `producthunt-about` | `GET /producthunt/product/{id}/about` | `id` (path string required) | `ApiKeyAuth` | `ProducthuntAboutResponse` |  |
| producthunt | `producthunt.alternatives` | `producthunt-alternatives` | `GET /producthunt/product/{id}/alternatives` | `id` (path string required)<br>`first` (query number)<br>`cursor` (query string)<br>`order` (query string)<br>`tags` (query string) | `ApiKeyAuth` | `ProducthuntAlternativesResponse` |  |
| producthunt | `producthunt.customers` | `producthunt-customers` | `GET /producthunt/product/{id}/customers` | `id` (path string required)<br>`order` (query "customers" \| "latest_launch")<br>`page` (query number)<br>`page_size` (query number) | `ApiKeyAuth` | `ProducthuntCustomersResponse` |  |
| producthunt | `producthunt.launches` | `producthunt-launches` | `GET /producthunt/product/{id}/launches` | `id` (path string required)<br>`cursor` (query string)<br>`order` (query string) | `ApiKeyAuth` | `ProducthuntLaunchesResponse` |  |
| producthunt | `producthunt.makers` | `producthunt-makers` | `GET /producthunt/product/{id}/makers` | `id` (path string required)<br>`cursor` (query string) | `ApiKeyAuth` | `ProducthuntMakersResponse` |  |
| producthunt | `producthunt.reviews` | `producthunt-reviews` | `GET /producthunt/product/{id}/reviews` | `id` (path string required) | `ApiKeyAuth` | `ProducthuntReviewsResponse` |  |
| producthunt | `producthunt.search` | `producthunt-search` | `GET /producthunt/search` | `query` (query string required)<br>`type` (query "product" \| "user" \| "launch")<br>`page` (query number)<br>`featured` (query boolean)<br>`topics` (query string) | `ApiKeyAuth` | `ProducthuntSearchResponse` |  |
