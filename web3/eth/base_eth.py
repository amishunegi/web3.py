from typing import Any, List, NoReturn, Optional, Tuple, Union
from eth_account import Account
from eth_typing import Address, ChecksumAddress, HexStr
from eth_utils import is_checksum_address, is_string
from eth_utils.toolz import assoc
from web3._utils.empty import Empty, empty
from web3._utils.encoding import to_hex
from web3.module import Module
from web3.types import ENS, BlockIdentifier, CallOverride, FilterParams, GasPriceStrategy, TxParams, Wei

class BaseEth(Module):
    _default_account: Union[ChecksumAddress, Empty] = empty
    _default_block: BlockIdentifier = 'latest'
    _default_contract_factory: Any = None
    _gas_price_strategy = None
    is_async = False
    account = Account()

    def namereg(self) -> NoReturn:
        pass

    def icap_namereg(self) -> NoReturn:
        pass

    @property
    def default_block(self) -> BlockIdentifier:
        pass

    @default_block.setter
    def default_block(self, value: BlockIdentifier) -> None:
        pass

    @property
    def default_account(self) -> Union[ChecksumAddress, Empty]:
        pass

    @default_account.setter
    def default_account(self, account: Union[ChecksumAddress, Empty]) -> None:
        pass

    def send_transaction_munger(self, transaction: TxParams) -> Tuple[TxParams]:
        pass

    def generate_gas_price(self, transaction_params: Optional[TxParams]=None) -> Optional[Wei]:
        pass

    def set_gas_price_strategy(self, gas_price_strategy: Optional[GasPriceStrategy]) -> None:
        pass

    def _eth_call_and_estimate_gas_munger(self, transaction: TxParams, block_identifier: Optional[BlockIdentifier]=None, state_override: Optional[CallOverride]=None) -> Union[Tuple[TxParams, BlockIdentifier], Tuple[TxParams, BlockIdentifier, CallOverride]]:
        pass

    def estimate_gas_munger(self, transaction: TxParams, block_identifier: Optional[BlockIdentifier]=None, state_override: Optional[CallOverride]=None) -> Union[Tuple[TxParams, BlockIdentifier], Tuple[TxParams, BlockIdentifier, CallOverride]]:
        pass

    def get_block_munger(self, block_identifier: BlockIdentifier, full_transactions: bool=False) -> Tuple[BlockIdentifier, bool]:
        pass

    def block_id_munger(self, account: Union[Address, ChecksumAddress, ENS], block_identifier: Optional[BlockIdentifier]=None) -> Tuple[Union[Address, ChecksumAddress, ENS], BlockIdentifier]:
        pass

    def get_storage_at_munger(self, account: Union[Address, ChecksumAddress, ENS], position: int, block_identifier: Optional[BlockIdentifier]=None) -> Tuple[Union[Address, ChecksumAddress, ENS], int, BlockIdentifier]:
        pass

    def call_munger(self, transaction: TxParams, block_identifier: Optional[BlockIdentifier]=None, state_override: Optional[CallOverride]=None) -> Union[Tuple[TxParams, BlockIdentifier], Tuple[TxParams, BlockIdentifier, CallOverride]]:
        pass

    def create_access_list_munger(self, transaction: TxParams, block_identifier: Optional[BlockIdentifier]=None) -> Tuple[TxParams, BlockIdentifier]:
        pass

    def sign_munger(self, account: Union[Address, ChecksumAddress, ENS], data: Union[int, bytes]=None, hexstr: HexStr=None, text: str=None) -> Tuple[Union[Address, ChecksumAddress, ENS], HexStr]:
        pass

    def filter_munger(self, filter_params: Optional[Union[str, FilterParams]]=None, filter_id: Optional[HexStr]=None) -> Union[List[FilterParams], List[HexStr], List[str]]:
        pass