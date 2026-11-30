# -*- mode: python ; coding: utf-8 -*-
import sys
from pathlib import Path

# Resolve paths relative to this .spec file (packaging/pyinstaller/)
SPEC_DIR = Path(SPECPATH).resolve()
ROOT_DIR = SPEC_DIR.parents[1]

ENTRY_SCRIPT = str(ROOT_DIR / "src" / "csd_klondike" / "csd-klondike.py")
ASSETS_DIR = str(ROOT_DIR / "assets")

# Pick the native executable icon based on the build OS
if sys.platform == "win32":
    APP_ICON = str(ROOT_DIR / "packaging" / "windows" / "app.ico")
elif sys.platform == "darwin":
    APP_ICON = str(ROOT_DIR / "packaging" / "macos" / "AppIcon.icns")
else:
    # Linux ELF binaries don't embed icons; the .desktop file provides it
    APP_ICON = None

a = Analysis(
    [ENTRY_SCRIPT],
    pathex=[str(ROOT_DIR / "src")],
    binaries=[],
    # Bundle the entire 'assets/' folder into 'assets/' inside the binary
    datas=[(ASSETS_DIR, "assets")],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="csd-klondike",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,             # Keep False: UPX often triggers false-positive antivirus flags
    console=False,         # Equivalent to --windowed (hides background terminal)
    icon=APP_ICON,
)

# On macOS, wrap the executable into a proper .app bundle
if sys.platform == "darwin":
    app = BUNDLE(
        exe,
        name="CSD Klondike.app",
        icon=APP_ICON,
        bundle_identifier="ca.csd.klondike",
    )
