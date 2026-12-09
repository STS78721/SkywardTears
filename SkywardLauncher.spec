# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['launcher\\SkywardLauncher.py'],
    pathex=['launcher'],
    binaries=[],
    datas=[
        ('launcher\\assets\\skyward.ico', 'assets'),
        ('runtime\\totk.png', 'assets'),
        ('runtime\\skyward_emblem.png', 'assets'),
        ('launcher\\skyward_version.txt', '.'),
        ('tools\\data\\expected-totkns2.json', 'tools\\data'),
        ('tools\\extract_nup.py', 'tools'),
    ],
    hiddenimports=['PIL._tkinter_finder', 'skyward_dump'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='SkywardLauncher',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['launcher\\assets\\skyward.ico'],
    version='launcher\\skyward_version_info.txt',
)
