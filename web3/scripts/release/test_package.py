from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from typing import Tuple
import venv

def create_venv(parent_path: Path) -> Path:
    pass

def find_wheel(project_path: Path) -> Path:
    pass

def install_wheel(venv_path: Path, wheel_path: Path, extras: Tuple[str, ...]=()) -> None:
    pass

def test_install_local_wheel() -> None:
    pass
if __name__ == '__main__':
    test_install_local_wheel()