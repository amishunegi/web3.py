import inspect
from io import UnsupportedOperation
from typing import TYPE_CHECKING, Any, Dict, List, Optional, Sequence, Union
from web3.exceptions import Web3ValidationError
from web3.module import Module
if TYPE_CHECKING:
    from web3.main import BaseWeb3

def _validate_init_params_and_return_if_found(module_class: Any) -> List[str]:
    pass

def attach_modules(parent_module: Union['BaseWeb3', 'Module'], module_definitions: Dict[str, Any], w3: Optional[Union['BaseWeb3', 'Module']]=None) -> None:
    pass