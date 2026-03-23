from abc import ABC, abstractmethod
from enum import Enum
import itertools
from typing import TYPE_CHECKING, Any, Collection, Dict, Iterable, List, Optional, Sequence, Tuple, Union, cast
from eth_abi import grammar
from eth_abi.codec import ABICodec
from eth_typing import ChecksumAddress, HexStr, Primitives, TypeStr
from eth_utils import encode_hex, event_abi_to_log_topic, is_list_like, keccak, to_bytes, to_dict, to_hex, to_tuple
from eth_utils.curried import apply_formatter_if
from eth_utils.toolz import complement, compose, cons, curry, valfilter
import web3
from web3._utils.abi import exclude_indexed_event_inputs, get_indexed_event_inputs, get_normalized_abi_arg_type, map_abi_data, named_tree, normalize_event_input_types
from web3._utils.encoding import encode_single_packed, hexstr_if_str
from web3._utils.normalizers import BASE_RETURN_NORMALIZERS
from web3.datastructures import AttributeDict
from web3.exceptions import InvalidEventABI, LogTopicError, MismatchedABI
from web3.types import ABIEvent, ABIEventParams, BlockIdentifier, EventData, FilterParams, LogReceipt
from web3.utils import get_abi_input_names
if TYPE_CHECKING:
    from web3 import AsyncWeb3, Web3
    from web3._utils.filters import AsyncLogFilter, LogFilter

def _log_entry_data_to_bytes(log_entry_data: Union[Primitives, HexStr, str]) -> bytes:
    pass

def construct_event_topic_set(event_abi: ABIEvent, abi_codec: ABICodec, arguments: Optional[Union[Sequence[Any], Dict[str, Any]]]=None) -> List[HexStr]:
    pass

def construct_event_data_set(event_abi: ABIEvent, abi_codec: ABICodec, arguments: Optional[Union[Sequence[Any], Dict[str, Any]]]=None) -> List[List[Optional[HexStr]]]:
    pass

def is_dynamic_sized_type(type_str: TypeStr) -> bool:
    pass

@to_tuple
def get_event_abi_types_for_decoding(event_inputs: Sequence[ABIEventParams]) -> Iterable[TypeStr]:
    """
    Event logs use the `keccak(value)` for indexed inputs of type `bytes` or
    `string`.  Because of this we need to modify the types so that we can
    decode the log entries using the correct types.
    """
    pass

@curry
def get_event_data(abi_codec: ABICodec, event_abi: ABIEvent, log_entry: LogReceipt) -> EventData:
    """
    Given an event ABI and a log entry for that event, return the decoded
    event data
    """
    pass

@to_tuple
def pop_singlets(seq: Sequence[Any]) -> Iterable[Any]:
    pass

@curry
def remove_trailing_from_seq(seq: Sequence[Any], remove_value: Optional[Any]=None) -> Sequence[Any]:
    pass
normalize_topic_list = compose(remove_trailing_from_seq(remove_value=None), pop_singlets)

def is_indexed(arg: Any) -> bool:
    pass
is_not_indexed = complement(is_indexed)

class BaseEventFilterBuilder:
    formatter = None
    _fromBlock = None
    _toBlock = None
    _address = None
    _immutable = False

    def __init__(self, event_abi: ABIEvent, abi_codec: ABICodec, formatter: Optional[EventData]=None) -> None:
        self.event_abi = event_abi
        self.abi_codec = abi_codec
        self.formatter = formatter
        self.event_topic = initialize_event_topics(self.event_abi)
        self.args = AttributeDict(_build_argument_filters_from_event_abi(event_abi, abi_codec))
        self._ordered_arg_names = tuple((arg['name'] for arg in event_abi['inputs']))

    @property
    def fromBlock(self) -> BlockIdentifier:
        pass

    @fromBlock.setter
    def fromBlock(self, value: BlockIdentifier) -> None:
        pass

    @property
    def toBlock(self) -> BlockIdentifier:
        pass

    @toBlock.setter
    def toBlock(self, value: BlockIdentifier) -> None:
        pass

    @property
    def address(self) -> ChecksumAddress:
        pass

    @address.setter
    def address(self, value: ChecksumAddress) -> None:
        pass

    @property
    def ordered_args(self) -> Tuple[Any, ...]:
        pass

    @property
    @to_tuple
    def indexed_args(self) -> Tuple[Any, ...]:
        pass

    @property
    @to_tuple
    def data_args(self) -> Tuple[Any, ...]:
        pass

    @property
    def topics(self) -> List[HexStr]:
        pass

    @property
    def data_argument_values(self) -> Tuple[Any, ...]:
        pass

    @property
    def filter_params(self) -> FilterParams:
        pass

class EventFilterBuilder(BaseEventFilterBuilder):

    def deploy(self, w3: 'Web3') -> 'LogFilter':
        pass

class AsyncEventFilterBuilder(BaseEventFilterBuilder):

    async def deploy(self, async_w3: 'AsyncWeb3') -> 'AsyncLogFilter':
        pass

def initialize_event_topics(event_abi: ABIEvent) -> Union[bytes, List[Any]]:
    pass

@to_dict
def _build_argument_filters_from_event_abi(event_abi: ABIEvent, abi_codec: ABICodec) -> Iterable[Tuple[str, 'BaseArgumentFilter']]:
    pass
array_to_tuple = apply_formatter_if(is_list_like, tuple)

@to_tuple
def _normalize_match_values(match_values: Collection[Any]) -> Iterable[Any]:
    pass

class BaseArgumentFilter(ABC):
    _match_values: Tuple[Any, ...] = None
    _immutable = False

    def __init__(self, arg_type: TypeStr) -> None:
        self.arg_type = arg_type

    def match_single(self, value: Any) -> None:
        pass

    def match_any(self, *values: Collection[Any]) -> None:
        pass

    @property
    @abstractmethod
    def match_values(self) -> None:
        pass

class DataArgumentFilter(BaseArgumentFilter):

    @property
    def match_values(self) -> Tuple[TypeStr, Tuple[Any, ...]]:
        pass

class TopicArgumentFilter(BaseArgumentFilter):

    def __init__(self, arg_type: TypeStr, abi_codec: ABICodec) -> None:
        self.abi_codec = abi_codec
        self.arg_type = arg_type

    @to_tuple
    def _get_match_values(self) -> Iterable[HexStr]:
        pass

    @property
    def match_values(self) -> Optional[Tuple[HexStr, ...]]:
        pass

    def _encode(self, value: Any) -> HexStr:
        pass

class EventLogErrorFlags(Enum):
    Discard = 'discard'
    Ignore = 'ignore'
    Strict = 'strict'
    Warn = 'warn'

    @classmethod
    def flag_options(self) -> List[str]:
        pass