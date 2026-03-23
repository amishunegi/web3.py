import itertools
from typing import TYPE_CHECKING, Any, Callable, Coroutine, Sequence, Tuple, cast
from eth_utils import is_text, to_bytes, to_text
from web3._utils.encoding import FriendlyJsonSerde, Web3JsonEncoder
from web3.exceptions import ProviderConnectionError
from web3.middleware import async_combine_middlewares
from web3.types import AsyncMiddleware, AsyncMiddlewareOnion, MiddlewareOnion, RPCEndpoint, RPCResponse
if TYPE_CHECKING:
    from web3 import AsyncWeb3, WebsocketProviderV2

class AsyncBaseProvider:
    _middlewares: Tuple[AsyncMiddleware, ...] = ()
    _request_func_cache: Tuple[Tuple[AsyncMiddleware, ...], Callable[..., Coroutine[Any, Any, RPCResponse]]] = (None, None)
    is_async = True
    has_persistent_connection = False
    global_ccip_read_enabled: bool = True
    ccip_read_max_redirects: int = 4

    @property
    def middlewares(self) -> Tuple[AsyncMiddleware, ...]:
        pass

    @middlewares.setter
    def middlewares(self, values: MiddlewareOnion) -> None:
        pass

    async def request_func(self, async_w3: 'AsyncWeb3', outer_middlewares: AsyncMiddlewareOnion) -> Callable[..., Coroutine[Any, Any, RPCResponse]]:
        pass

    async def _generate_request_func(self, async_w3: 'AsyncWeb3', middlewares: Sequence[AsyncMiddleware]) -> Callable[..., Coroutine[Any, Any, RPCResponse]]:
        pass

    async def make_request(self, method: RPCEndpoint, params: Any) -> RPCResponse:
        pass

    async def is_connected(self, show_traceback: bool=False) -> bool:
        pass

class AsyncJSONBaseProvider(AsyncBaseProvider):

    def __init__(self) -> None:
        super().__init__()
        self.request_counter = itertools.count()

    def encode_rpc_request(self, method: RPCEndpoint, params: Any) -> bytes:
        pass

    def decode_rpc_response(self, raw_response: bytes) -> RPCResponse:
        pass

    async def is_connected(self, show_traceback: bool=False) -> bool:
        pass