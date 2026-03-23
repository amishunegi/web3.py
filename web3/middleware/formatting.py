from typing import TYPE_CHECKING, Any, Callable, Coroutine, Optional, cast
from eth_utils.toolz import assoc, curry, merge
from web3.types import AsyncMiddleware, AsyncMiddlewareCoroutine, EthSubscriptionParams, Formatters, FormattersDict, Literal, Middleware, RPCEndpoint, RPCResponse
if TYPE_CHECKING:
    from web3 import AsyncWeb3, Web3
    from web3.providers import PersistentConnectionProvider
FORMATTER_DEFAULTS: FormattersDict = {'request_formatters': {}, 'result_formatters': {}, 'error_formatters': {}}

@curry
def _apply_response_formatters(method: RPCEndpoint, result_formatters: Formatters, error_formatters: Formatters, response: RPCResponse) -> RPCResponse:
    pass

def construct_formatting_middleware(request_formatters: Optional[Formatters]=None, result_formatters: Optional[Formatters]=None, error_formatters: Optional[Formatters]=None) -> Middleware:
    pass

def construct_web3_formatting_middleware(web3_formatters_builder: Callable[['Web3', RPCEndpoint], FormattersDict]) -> Middleware:
    pass

async def async_construct_formatting_middleware(request_formatters: Optional[Formatters]=None, result_formatters: Optional[Formatters]=None, error_formatters: Optional[Formatters]=None) -> AsyncMiddleware:
    pass

async def async_construct_web3_formatting_middleware(async_web3_formatters_builder: Callable[['AsyncWeb3', RPCEndpoint], Coroutine[Any, Any, FormattersDict]]) -> Callable[[Callable[[RPCEndpoint, Any], Any], 'AsyncWeb3'], Coroutine[Any, Any, AsyncMiddlewareCoroutine]]:
    pass