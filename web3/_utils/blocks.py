from typing import Any, Optional
from eth_utils import is_bytes, is_hex, is_integer, is_string, is_text, remove_0x_prefix
from eth_utils.toolz import curry
from web3.types import RPCEndpoint

def is_predefined_block_number(value: Any) -> bool:
    pass

def is_hex_encoded_block_hash(value: Any) -> bool:
    pass

def is_hex_encoded_block_number(value: Any) -> bool:
    pass

@curry
def select_method_for_block_identifier(value: Any, if_hash: RPCEndpoint, if_number: RPCEndpoint, if_predefined: RPCEndpoint) -> Optional[RPCEndpoint]:
    pass