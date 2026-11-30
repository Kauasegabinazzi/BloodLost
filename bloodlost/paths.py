import os
import sys
from pathlib import Path

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent))


def asset(relative_path):
    """Caminho absoluto de um asset, funcionando em Windows/Linux e no build do PyInstaller."""
    return str(BASE_DIR.joinpath(*relative_path.split("/")))


def user_data_dir():
    """Pasta gravável para saves (o .exe pode estar numa pasta sem permissão de escrita)."""
    if sys.platform == "win32":
        root = Path(os.environ.get("APPDATA", Path.home()))
    elif sys.platform == "darwin":
        root = Path.home() / "Library" / "Application Support"
    else:
        root = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
    folder = root / "BloodLost"
    folder.mkdir(parents=True, exist_ok=True)
    return folder
