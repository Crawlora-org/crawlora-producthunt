"""Typed Product Hunt client for the Crawlora hosted API."""

from .platform import ProductHuntClient, AsyncProductHuntClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ProductHuntClient
AsyncClient = AsyncProductHuntClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Product Hunt'
PLATFORM = 'producthunt'
CONTRACT_REVISION = 'sha256:67b9b7fa51103bcbe7468ff1b50a3c318851041960e45b980376fb4cecc0bd83'

__all__ = [
    "ProductHuntClient", "AsyncProductHuntClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
