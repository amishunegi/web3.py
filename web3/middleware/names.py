from typing import TYPE_CHECKING, Any, Callable, Dict, Sequence, Union
from toolz import merge
from web3._utils.normalizers import abi_ens_resolver, async_abi_ens_resolver
from web3._utils.rpc_abi import RPC_ABIS, abi_request_formatters
from web3.types import AsyncMiddlewareCoroutine, Middleware, RPCEndpoint
from .._utils.abi import abi_data_tree, async_data_tree_map, strip_abi_type
from .._utils.formatters import recursive_map
from .formatting import construct_formatting_middleware
if TYPE_CHECKING:
    from web3 import AsyncWeb3, Web3

def name_to_address_middleware(w3: 'Web3') -> Middleware:
    pass

def _is_logs_subscription_with_optional_args(method: RPCEndpoint, params: Any) -> bool:
    pass

async def async_format_all_ens_names_to_address(async_web3: 'AsyncWeb3', abi_types_for_method: Sequence[Any], data: Sequence[Any]) -> Sequence[Any]:
    pass

async def async_apply_ens_to_address_conversion(async_web3: 'AsyncWeb3', params: Any, abi_types_for_method: Union[Sequence[str], Dict[str, str]]) -> Any:
    pass

async def async_name_to_address_middleware(make_request: Callable[[RPCEndpoint, Any], Any], async_w3: 'AsyncWeb3') -> AsyncMiddlewareCoroutine:
    pass