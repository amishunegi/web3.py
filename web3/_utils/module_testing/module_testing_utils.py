import pytest
import time
from typing import TYPE_CHECKING, Any, Collection, Dict, Generator, Optional, Sequence, Union
from aiohttp import ClientTimeout
from eth_typing import ChecksumAddress, HexStr
from eth_utils import is_same_address
from flaky import flaky
from hexbytes import HexBytes
from web3._utils.compat import Literal
from web3._utils.request import async_cache_and_return_session, asyncio, cache_and_return_session
from web3.types import BlockData, LogReceipt
if TYPE_CHECKING:
    from _pytest.monkeypatch import MonkeyPatch
    from aiohttp import ClientResponse
    from requests import Response
    from web3 import Web3
    from web3._utils.compat import Self
'\nflaky_geth_dev_mining decorator for tests requiring a pending block\nfor the duration of the test. This behavior can be flaky\ndue to timing of the test running as a block is mined.\n'
flaky_geth_dev_mining = flaky(max_runs=3)

def mine_pending_block(w3: 'Web3') -> None:
    pass

def assert_contains_log(result: Sequence[LogReceipt], block_with_txn_with_log: BlockData, emitter_contract_address: ChecksumAddress, txn_hash_with_log: HexStr) -> None:
    pass

def mock_offchain_lookup_request_response(monkeypatch: 'MonkeyPatch', http_method: Literal['GET', 'POST']='GET', mocked_request_url: str=None, mocked_status_code: int=200, mocked_json_data: str='0x', json_data_field: str='data', sender: str=None, calldata: str=None) -> None:
    pass

def async_mock_offchain_lookup_request_response(monkeypatch: 'MonkeyPatch', http_method: Literal['GET', 'POST']='GET', mocked_request_url: str=None, mocked_status_code: int=200, mocked_json_data: str='0x', json_data_field: str='data', sender: str=None, calldata: str=None) -> None:
    pass

class WebsocketMessageStreamMock:
    closed: bool = False

    def __init__(self, messages: Optional[Collection[bytes]]=None, raise_exception: Optional[Exception]=None) -> None:
        self.queue = asyncio.Queue()
        for msg in messages or []:
            self.queue.put_nowait(msg)
        self.raise_exception = raise_exception

    def __await__(self) -> Generator[Any, Any, 'Self']:

        async def __async_init__() -> 'Self':
            return self
        return __async_init__().__await__()

    def __aiter__(self) -> 'Self':
        return self

    async def __anext__(self) -> bytes:
        return await self.recv()

    async def recv(self) -> bytes:
        pass

    @staticmethod
    async def pong() -> Literal[False]:
        pass

    async def connect(self) -> None:
        pass

    async def send(self, data: bytes) -> None:
        pass

    async def close(self) -> None:
        pass