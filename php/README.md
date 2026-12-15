# Crawlora Product Hunt API client for PHP (`crawlora/producthunt`)

This PHP package calls Crawlora's hosted Product Hunt API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering product discovery, launches, alternatives, makers, reviews, and category listings. It does not call or scrape Product Hunt directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-php-pricing)

## Install

```sh
composer require crawlora/producthunt
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Producthunt\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("producthunt-search", ['query' => 'Notion', 'type' => 'product']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported Product Hunt API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-producthunt). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/docs/usage.md).
