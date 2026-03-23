import asyncio
from concurrent.futures import ThreadPoolExecutor
import logging
import os
import threading
from typing import Any, Dict, List, Optional, Union
from aiohttp import ClientResponse, ClientSession, ClientTimeout
from eth_typing import URI
import requests
from web3._utils.async_caching import async_lock
from web3._utils.caching import generate_cache_key
from web3.utils.caching import SimpleCache
logger = logging.getLogger(__name__)
DEFAULT_TIMEOUT = 10

def get_default_http_endpoint() -> URI:
    pass
_session_cache = SimpleCache()
_session_cache_lock = threading.Lock()

def cache_and_return_session(endpoint_uri: URI, session: requests.Session=None) -> requests.Session:
    pass

def get_response_from_get_request(endpoint_uri: URI, *args: Any, **kwargs: Any) -> requests.Response:
    pass

def json_make_get_request(endpoint_uri: URI, *args: Any, **kwargs: Any) -> Dict[str, Any]:
    pass

def get_response_from_post_request(endpoint_uri: URI, *args: Any, **kwargs: Any) -> requests.Response:
    pass

def make_post_request(endpoint_uri: URI, data: Union[bytes, Dict[str, Any]], *args: Any, **kwargs: Any) -> bytes:
    pass

def _close_evicted_sessions(evicted_sessions: List[requests.Session]) -> None:
    pass
_async_session_cache = SimpleCache()
_async_session_cache_lock = threading.Lock()
_async_session_pool = ThreadPoolExecutor(max_workers=1)

async def async_cache_and_return_session(endpoint_uri: URI, session: Optional[ClientSession]=None) -> ClientSession:
    pass

async def async_get_response_from_get_request(endpoint_uri: URI, *args: Any, **kwargs: Any) -> ClientResponse:
    pass

async def async_json_make_get_request(endpoint_uri: URI, *args: Any, **kwargs: Any) -> Dict[str, Any]:
    pass

async def async_get_response_from_post_request(endpoint_uri: URI, *args: Any, **kwargs: Any) -> ClientResponse:
    pass

async def async_make_post_request(endpoint_uri: URI, data: Union[bytes, Dict[str, Any]], *args: Any, **kwargs: Any) -> bytes:
    pass

async def async_get_json_from_client_response(response: ClientResponse) -> Dict[str, Any]:
    pass

def _async_close_evicted_sessions(evicted_sessions: List[ClientSession]) -> None:
    pass