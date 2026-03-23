from typing import TYPE_CHECKING, Any, Callable, Dict, List, Optional, Sequence, Tuple, Type, Union, cast, overload
import warnings
from eth_typing import Address, BlockNumber, ChecksumAddress, HexStr
from eth_utils.toolz import merge
from hexbytes import HexBytes
from web3._utils.blocks import select_method_for_block_identifier
from web3._utils.fee_utils import fee_history_priority_fee
from web3._utils.filters import Filter, select_filter_method
from web3._utils.rpc_abi import RPC
from web3._utils.threads import Timeout
from web3._utils.transactions import assert_valid_transaction_params, extract_valid_transaction_params, get_required_transaction, replace_transaction
from web3.contract import Contract, ContractCaller
from web3.eth.base_eth import BaseEth
from web3.exceptions import MethodUnavailable, OffchainLookup, TimeExhausted, TooManyRequests, TransactionIndexingInProgress, TransactionNotFound
from web3.method import Method, default_root_munger
from web3.types import ENS, BlockData, BlockIdentifier, BlockParams, CallOverride, CreateAccessListResponse, FeeHistory, FilterParams, LogReceipt, MerkleProof, Nonce, SignedTx, SyncStatus, TxData, TxParams, TxReceipt, Uncle, Wei, _Hash32
from web3.utils import handle_offchain_lookup
if TYPE_CHECKING:
    from web3 import Web3

class Eth(BaseEth):
    w3: 'Web3'
    _default_contract_factory: Type[Union[Contract, ContractCaller]] = Contract
    _accounts: Method[Callable[[], Tuple[ChecksumAddress]]] = Method(RPC.eth_accounts, is_property=True)

    @property
    def accounts(self) -> Tuple[ChecksumAddress]:
        pass
    _hashrate: Method[Callable[[], int]] = Method(RPC.eth_hashrate, is_property=True)

    @property
    def hashrate(self) -> int:
        pass
    get_block_number: Method[Callable[[], BlockNumber]] = Method(RPC.eth_blockNumber, is_property=True)

    @property
    def block_number(self) -> BlockNumber:
        pass
    _chain_id: Method[Callable[[], int]] = Method(RPC.eth_chainId, is_property=True)

    @property
    def chain_id(self) -> int:
        pass
    _coinbase: Method[Callable[[], ChecksumAddress]] = Method(RPC.eth_coinbase, is_property=True)

    @property
    def coinbase(self) -> ChecksumAddress:
        pass
    _gas_price: Method[Callable[[], Wei]] = Method(RPC.eth_gasPrice, is_property=True)

    @property
    def gas_price(self) -> Wei:
        pass
    _max_priority_fee: Method[Callable[[], Wei]] = Method(RPC.eth_maxPriorityFeePerGas, is_property=True)

    @property
    def max_priority_fee(self) -> Wei:
        """
        Try to use eth_maxPriorityFeePerGas but, since this is not part
        of the spec and is only supported by some clients, fall back to
        an eth_feeHistory calculation with min and max caps.
        """
        pass
    _mining: Method[Callable[[], bool]] = Method(RPC.eth_mining, is_property=True)

    @property
    def mining(self) -> bool:
        pass
    _syncing: Method[Callable[[], Union[SyncStatus, bool]]] = Method(RPC.eth_syncing, is_property=True)

    @property
    def syncing(self) -> Union[SyncStatus, bool]:
        pass
    _fee_history: Method[Callable[[int, Union[BlockParams, BlockNumber], Optional[List[float]]], FeeHistory]] = Method(RPC.eth_feeHistory, mungers=[default_root_munger])

    def fee_history(self, block_count: int, newest_block: Union[BlockParams, BlockNumber], reward_percentiles: Optional[List[float]]=None) -> FeeHistory:
        pass
    _call: Method[Callable[[TxParams, Optional[BlockIdentifier], Optional[CallOverride]], HexBytes]] = Method(RPC.eth_call, mungers=[BaseEth.call_munger])

    def call(self, transaction: TxParams, block_identifier: Optional[BlockIdentifier]=None, state_override: Optional[CallOverride]=None, ccip_read_enabled: Optional[bool]=None) -> HexBytes:
        pass

    def _durin_call(self, transaction: TxParams, block_identifier: Optional[BlockIdentifier]=None, state_override: Optional[CallOverride]=None) -> HexBytes:
        pass
    _create_access_list: Method[Callable[[TxParams, Optional[BlockIdentifier]], CreateAccessListResponse]] = Method(RPC.eth_createAccessList, mungers=[BaseEth.create_access_list_munger])

    def create_access_list(self, transaction: TxParams, block_identifier: Optional[BlockIdentifier]=None) -> CreateAccessListResponse:
        pass
    _estimate_gas: Method[Callable[[TxParams, Optional[BlockIdentifier], Optional[CallOverride]], int]] = Method(RPC.eth_estimateGas, mungers=[BaseEth.estimate_gas_munger])

    def estimate_gas(self, transaction: TxParams, block_identifier: Optional[BlockIdentifier]=None, state_override: Optional[CallOverride]=None) -> int:
        pass
    _get_transaction: Method[Callable[[_Hash32], TxData]] = Method(RPC.eth_getTransactionByHash, mungers=[default_root_munger])

    def get_transaction(self, transaction_hash: _Hash32) -> TxData:
        pass
    _get_raw_transaction: Method[Callable[[_Hash32], HexBytes]] = Method(RPC.eth_getRawTransactionByHash, mungers=[default_root_munger])

    def get_raw_transaction(self, transaction_hash: _Hash32) -> HexBytes:
        pass
    get_transaction_by_block: Method[Callable[[BlockIdentifier, int], TxData]] = Method(method_choice_depends_on_args=select_method_for_block_identifier(if_predefined=RPC.eth_getTransactionByBlockNumberAndIndex, if_hash=RPC.eth_getTransactionByBlockHashAndIndex, if_number=RPC.eth_getTransactionByBlockNumberAndIndex), mungers=[default_root_munger])
    _get_raw_transaction_by_block: Method[Callable[[BlockIdentifier, int], HexBytes]] = Method(method_choice_depends_on_args=select_method_for_block_identifier(if_predefined=RPC.eth_getRawTransactionByBlockNumberAndIndex, if_hash=RPC.eth_getRawTransactionByBlockHashAndIndex, if_number=RPC.eth_getRawTransactionByBlockNumberAndIndex), mungers=[default_root_munger])

    def get_raw_transaction_by_block(self, block_identifier: BlockIdentifier, index: int) -> HexBytes:
        pass
    get_block_transaction_count: Method[Callable[[BlockIdentifier], int]] = Method(method_choice_depends_on_args=select_method_for_block_identifier(if_predefined=RPC.eth_getBlockTransactionCountByNumber, if_hash=RPC.eth_getBlockTransactionCountByHash, if_number=RPC.eth_getBlockTransactionCountByNumber), mungers=[default_root_munger])
    _send_transaction: Method[Callable[[TxParams], HexBytes]] = Method(RPC.eth_sendTransaction, mungers=[BaseEth.send_transaction_munger])

    def send_transaction(self, transaction: TxParams) -> HexBytes:
        pass
    _send_raw_transaction: Method[Callable[[Union[HexStr, bytes]], HexBytes]] = Method(RPC.eth_sendRawTransaction, mungers=[default_root_munger])

    def send_raw_transaction(self, transaction: Union[HexStr, bytes]) -> HexBytes:
        pass
    _get_block: Method[Callable[[BlockIdentifier, bool], BlockData]] = Method(method_choice_depends_on_args=select_method_for_block_identifier(if_predefined=RPC.eth_getBlockByNumber, if_hash=RPC.eth_getBlockByHash, if_number=RPC.eth_getBlockByNumber), mungers=[BaseEth.get_block_munger])

    def get_block(self, block_identifier: BlockIdentifier, full_transactions: bool=False) -> BlockData:
        pass
    _get_balance: Method[Callable[[Union[Address, ChecksumAddress, ENS], Optional[BlockIdentifier]], Wei]] = Method(RPC.eth_getBalance, mungers=[BaseEth.block_id_munger])

    def get_balance(self, account: Union[Address, ChecksumAddress, ENS], block_identifier: Optional[BlockIdentifier]=None) -> Wei:
        pass
    _get_code: Method[Callable[[Union[Address, ChecksumAddress, ENS], Optional[BlockIdentifier]], HexBytes]] = Method(RPC.eth_getCode, mungers=[BaseEth.block_id_munger])

    def get_code(self, account: Union[Address, ChecksumAddress, ENS], block_identifier: Optional[BlockIdentifier]=None) -> HexBytes:
        pass
    _get_logs: Method[Callable[[FilterParams], List[LogReceipt]]] = Method(RPC.eth_getLogs, mungers=[default_root_munger])

    def get_logs(self, filter_params: FilterParams) -> List[LogReceipt]:
        pass
    _get_transaction_count: Method[Callable[[Union[Address, ChecksumAddress, ENS], Optional[BlockIdentifier]], Nonce]] = Method(RPC.eth_getTransactionCount, mungers=[BaseEth.block_id_munger])

    def get_transaction_count(self, account: Union[Address, ChecksumAddress, ENS], block_identifier: Optional[BlockIdentifier]=None) -> Nonce:
        pass
    _transaction_receipt: Method[Callable[[_Hash32], TxReceipt]] = Method(RPC.eth_getTransactionReceipt, mungers=[default_root_munger])

    def get_transaction_receipt(self, transaction_hash: _Hash32) -> TxReceipt:
        pass

    def wait_for_transaction_receipt(self, transaction_hash: _Hash32, timeout: float=120, poll_latency: float=0.1) -> TxReceipt:
        pass
    _get_storage_at: Method[Callable[[Union[Address, ChecksumAddress, ENS], int, Optional[BlockIdentifier]], HexBytes]] = Method(RPC.eth_getStorageAt, mungers=[BaseEth.get_storage_at_munger])

    def get_storage_at(self, account: Union[Address, ChecksumAddress, ENS], position: int, block_identifier: Optional[BlockIdentifier]=None) -> HexBytes:
        pass

    def get_proof_munger(self, account: Union[Address, ChecksumAddress, ENS], positions: Sequence[int], block_identifier: Optional[BlockIdentifier]=None) -> Tuple[Union[Address, ChecksumAddress, ENS], Sequence[int], Optional[BlockIdentifier]]:
        pass
    get_proof: Method[Callable[[Tuple[Union[Address, ChecksumAddress, ENS], Sequence[int], Optional[BlockIdentifier]]], MerkleProof]] = Method(RPC.eth_getProof, mungers=[get_proof_munger])
    get_uncle_count: Method[Callable[[BlockIdentifier], int]] = Method(method_choice_depends_on_args=select_method_for_block_identifier(if_predefined=RPC.eth_getUncleCountByBlockNumber, if_hash=RPC.eth_getUncleCountByBlockHash, if_number=RPC.eth_getUncleCountByBlockNumber), mungers=[default_root_munger])
    get_uncle_by_block: Method[Callable[[BlockIdentifier, int], Uncle]] = Method(method_choice_depends_on_args=select_method_for_block_identifier(if_predefined=RPC.eth_getUncleByBlockNumberAndIndex, if_hash=RPC.eth_getUncleByBlockHashAndIndex, if_number=RPC.eth_getUncleByBlockNumberAndIndex), mungers=[default_root_munger])

    def replace_transaction(self, transaction_hash: _Hash32, new_transaction: TxParams) -> HexBytes:
        pass

    def modify_transaction(self, transaction_hash: _Hash32, **transaction_params: Any) -> HexBytes:
        pass
    sign: Method[Callable[..., HexStr]] = Method(RPC.eth_sign, mungers=[BaseEth.sign_munger])
    sign_transaction: Method[Callable[[TxParams], SignedTx]] = Method(RPC.eth_signTransaction, mungers=[default_root_munger])
    sign_typed_data: Method[Callable[[Union[Address, ChecksumAddress, ENS], Dict[str, Any]], HexStr]] = Method(RPC.eth_signTypedData, mungers=[default_root_munger])
    filter: Method[Callable[[Optional[Union[str, FilterParams, HexStr]]], Filter]] = Method(method_choice_depends_on_args=select_filter_method(if_new_block_filter=RPC.eth_newBlockFilter, if_new_pending_transaction_filter=RPC.eth_newPendingTransactionFilter, if_new_filter=RPC.eth_newFilter), mungers=[BaseEth.filter_munger])
    get_filter_changes: Method[Callable[[HexStr], List[LogReceipt]]] = Method(RPC.eth_getFilterChanges, mungers=[default_root_munger])
    get_filter_logs: Method[Callable[[HexStr], List[LogReceipt]]] = Method(RPC.eth_getFilterLogs, mungers=[default_root_munger])
    uninstall_filter: Method[Callable[[HexStr], bool]] = Method(RPC.eth_uninstallFilter, mungers=[default_root_munger])
    submit_hashrate: Method[Callable[[int, _Hash32], bool]] = Method(RPC.eth_submitHashrate, mungers=[default_root_munger])
    get_work: Method[Callable[[], List[HexBytes]]] = Method(RPC.eth_getWork, is_property=True)
    submit_work: Method[Callable[[int, _Hash32, _Hash32], bool]] = Method(RPC.eth_submitWork, mungers=[default_root_munger])

    @overload
    def contract(self, address: None=None, **kwargs: Any) -> Type[Contract]:
        pass

    @overload
    def contract(self, address: Union[Address, ChecksumAddress, ENS], **kwargs: Any) -> Contract:
        pass

    def contract(self, address: Optional[Union[Address, ChecksumAddress, ENS]]=None, **kwargs: Any) -> Union[Type[Contract], Contract]:
        pass

    def set_contract_factory(self, contract_factory: Type[Union[Contract, ContractCaller]]) -> None:
        pass