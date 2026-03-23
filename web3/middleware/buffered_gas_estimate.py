from typing import TYPE_CHECKING, Any, Callable
from eth_utils.toolz import assoc
from web3._utils.async_transactions import get_buffered_gas_estimate as async_get_buffered_gas_estimate
from web3._utils.transactions import get_buffered_gas_estimate
from web3.types import AsyncMiddlewareCoroutine, RPCEndpoint, RPCResponse
if TYPE_CHECKING:
    from web3.main import AsyncWeb3, Web3

def buffered_gas_estimate_middleware(make_request: Callable[[RPCEndpoint, Any], Any], w3: 'Web3') -> Callable[[RPCEndpoint, Any], RPCResponse]:
    pass

async def async_buffered_gas_estimate_middleware(make_request: Callable[[RPCEndpoint, Any], Any], w3: 'AsyncWeb3') -> AsyncMiddlewareCoroutine:
    pass