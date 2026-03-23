from collections.abc import Mapping
from typing import Any, Callable, Dict, Iterable, Tuple, TypeVar
from eth_typing import HexStr
from eth_utils import is_dict, is_list_like, is_string, to_dict
from eth_utils.curried import apply_formatter_at_index
from eth_utils.toolz import compose, curry, dissoc
from web3._utils.decorators import reject_recursive_repeats
TReturn = TypeVar('TReturn')
TValue = TypeVar('TValue')

def hex_to_integer(value: HexStr) -> int:
    pass
integer_to_hex = hex

def apply_formatters_to_args(*formatters: Callable[[TValue], TReturn]) -> Callable[..., TReturn]:
    pass

def map_collection(func: Callable[..., TReturn], collection: Any) -> Any:
    """
    Apply func to each element of a collection, or value of a dictionary.
    If the value is not a collection, return it unmodified
    """
    pass

@reject_recursive_repeats
def recursive_map(func: Callable[..., TReturn], data: Any) -> TReturn:
    """
    Apply func to data, and any collection items inside data (using map_collection).
    Define func so that it only applies to the type of value that you
    want it to apply to.
    """
    pass

def static_return(value: TValue) -> Callable[..., TValue]:
    pass

def static_result(value: TValue) -> Callable[..., Dict[str, TValue]]:
    pass

@curry
@to_dict
def apply_key_map(key_mappings: Dict[Any, Any], value: Dict[Any, Any]) -> Iterable[Tuple[Any, Any]]:
    pass

def is_array_of_strings(value: Any) -> bool:
    pass

def is_array_of_dicts(value: Any) -> bool:
    pass

@curry
def remove_key_if(key: Any, remove_if: Callable[[Dict[Any, Any]], bool], input_dict: Dict[Any, Any]) -> Dict[Any, Any]:
    pass