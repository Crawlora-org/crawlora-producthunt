import os

from crawlora_producthunt import ProductHuntClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ProductHuntClient(api_key=api_key) as client:
    search = client.search(query='Notion', type='product')
    print('search', search)
    category = client.category(slug='productivity')
    print('category', category)
