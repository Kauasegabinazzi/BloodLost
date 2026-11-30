"""Gera o executável em dist/BloodLost (Windows: BloodLost.exe). Uso: python build.py"""
import os
import sys
from pathlib import Path

import PyInstaller.__main__

ROOT = Path(__file__).resolve().parent
sep = os.pathsep

PyInstaller.__main__.run(
    [
        str(ROOT / "main.py"),
        "--name=BloodLost",
        "--noconfirm",
        "--windowed",
        "--onedir",
        f"--icon={ROOT / 'sprites' / 'Item' / 'life.png'}",
    ]
    + [f"--add-data={ROOT / folder}{sep}{folder}" for folder in ("sprites", "music", "fonts")]
    + sys.argv[1:]
)
