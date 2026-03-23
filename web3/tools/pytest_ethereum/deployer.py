from typing import Any, Callable, Dict
from eth_typing import ContractName
from ethpm import Package
from web3.tools.pytest_ethereum.exceptions import DeployerError
from web3.tools.pytest_ethereum.linker import deploy, linker

class Deployer:

    def __init__(self, package: Package) -> None:
        if not isinstance(package, Package):
            raise TypeError(f'Expected a Package object, instead received {type(package)}.')
        self.package = package
        self.strategies: Dict[str, Callable[[Package], Package]] = {}

    def deploy(self, contract_type: ContractName, *args: Any, **kwargs: Any) -> Package:
        pass

    def register_strategy(self, contract_type: ContractName, strategy: Callable[[Package], Package]) -> None:
        pass