# Crawlora Product Hunt API client for Java

The official Java client for Crawlora's hosted Product Hunt API. It exposes 11 endpoints covering product discovery, launches, alternatives, makers, reviews, and category listings. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-producthunt</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-java-console) to get an API key.

```java
import net.crawlora.producthunt.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "Notion"), Map.entry("type", "product")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Product Hunt API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-producthunt)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-java-api-docs)
