# Crawlora Product Hunt Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| producthunt | `producthunt.category` | `producthunt-category` | `GET /producthunt/category/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `ProducthuntCategoryResponse` |  |
| producthunt | `producthunt.category_products` | `producthunt-category-products` | `GET /producthunt/category/{slug}/products` | `slug` (path String required)<br>`cursor` (query String)<br>`page_size` (query i64)<br>`featured_only` (query bool)<br>`order` (query String)<br>`page` (query i64)<br>`tags` (query String) | `ApiKeyAuth` | `ProducthuntCategoryProductsResponse` |  |
| producthunt | `producthunt.leaderboard` | `producthunt-leaderboard` | `GET /producthunt/leaderboard` | `scope` (query String enum{daily, weekly, monthly, yearly})<br>`date` (query String)<br>`year` (query i64)<br>`month` (query i64)<br>`day` (query i64)<br>`week` (query i64)<br>`featured` (query bool)<br>`order` (query String)<br>`cursor` (query String) | `ApiKeyAuth` | `ProducthuntLeaderboardResponse` |  |
| producthunt | `producthunt.product` | `producthunt-product` | `GET /producthunt/product/{id}` | `id` (path String required) | `ApiKeyAuth` | `ProducthuntProductResponse` |  |
| producthunt | `producthunt.about` | `producthunt-about` | `GET /producthunt/product/{id}/about` | `id` (path String required) | `ApiKeyAuth` | `ProducthuntAboutResponse` |  |
| producthunt | `producthunt.alternatives` | `producthunt-alternatives` | `GET /producthunt/product/{id}/alternatives` | `id` (path String required)<br>`first` (query i64)<br>`cursor` (query String)<br>`order` (query String)<br>`tags` (query String) | `ApiKeyAuth` | `ProducthuntAlternativesResponse` |  |
| producthunt | `producthunt.customers` | `producthunt-customers` | `GET /producthunt/product/{id}/customers` | `id` (path String required)<br>`order` (query String enum{customers, latest_launch})<br>`page` (query i64)<br>`page_size` (query i64) | `ApiKeyAuth` | `ProducthuntCustomersResponse` |  |
| producthunt | `producthunt.launches` | `producthunt-launches` | `GET /producthunt/product/{id}/launches` | `id` (path String required)<br>`cursor` (query String)<br>`order` (query String) | `ApiKeyAuth` | `ProducthuntLaunchesResponse` |  |
| producthunt | `producthunt.makers` | `producthunt-makers` | `GET /producthunt/product/{id}/makers` | `id` (path String required)<br>`cursor` (query String) | `ApiKeyAuth` | `ProducthuntMakersResponse` |  |
| producthunt | `producthunt.reviews` | `producthunt-reviews` | `GET /producthunt/product/{id}/reviews` | `id` (path String required) | `ApiKeyAuth` | `ProducthuntReviewsResponse` |  |
| producthunt | `producthunt.search` | `producthunt-search` | `GET /producthunt/search` | `query` (query String required)<br>`type` (query String enum{product, user, launch})<br>`page` (query i64)<br>`featured` (query bool)<br>`topics` (query String) | `ApiKeyAuth` | `ProducthuntSearchResponse` |  |
