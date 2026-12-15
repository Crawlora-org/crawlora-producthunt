# @crawlora-org/producthunt — Product Hunt API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Product Hunt API.
It exposes 11 API endpoints for product discovery, launches, alternatives, makers, reviews, and category listings through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-javascript-homepage). It does not run a browser or scrape Product Hunt locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Product Hunt or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-javascript-pricing)

## Install

```sh
npm install @crawlora-org/producthunt
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ProductHuntClient } from "@crawlora-org/producthunt";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ProductHuntClient({ apiKey });
const result1 = await client.search({ query: "Notion", type: "product" });
console.log(result1);
const result2 = await client.category({ slug: "productivity" });
console.log(result2);
```

The client also exports `Client` as an alias for `ProductHuntClient`. Operation
methods are available directly in camelCase and through the `producthunt`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Product Hunt API endpoints

This package exposes each route below as a direct method and through the `producthunt` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
