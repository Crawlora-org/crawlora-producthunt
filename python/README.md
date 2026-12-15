# crawlora-producthunt — Product Hunt API client for Python

Python client for Crawlora's hosted Product Hunt API. It exposes 11 API endpoints covering product discovery, launches, alternatives, makers, reviews, and category listings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-python-homepage); the package does not run a browser or scrape
Product Hunt locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Product Hunt or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-python-pricing)

## Install

```sh
python -m pip install crawlora-producthunt
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=producthunt-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_producthunt import ProductHuntClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ProductHuntClient(api_key=api_key) as client:
    result_1 = client.search(query='Notion', type='product')
    print(result_1)
    result_2 = client.category(slug='productivity')
    print(result_2)
```

The package also exports `Client` as an alias for `ProductHuntClient`. Operation
methods are available directly in snake_case and through the `producthunt`
group. The async package client is `AsyncProductHuntClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_producthunt import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='Notion', type='product')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/examples/python.py) for a complete usage example.

## Supported Product Hunt API endpoints

This package exposes every route below through direct snake_case methods and the `producthunt` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-producthunt/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
