# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec for EPF Projection Calculator.
#
# Build:   pyinstaller epf_calculator.spec
# Output:  dist/EPF_Projection_Calculator.exe  (single file, no console window)

a = Analysis(
    ['EPF_Projection_Calculator.py'],
    pathex=[],
    binaries=[],
    datas=[('VERSION', '.')],   # bundled so the app can read its version at runtime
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
    name='EPF_Projection_Calculator',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,              # GUI app: hide the terminal window
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,                  # set to 'app.ico' to use your own icon
)
