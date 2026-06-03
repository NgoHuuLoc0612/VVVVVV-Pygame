# -*- mode: python ; coding: utf-8 -*-
# File cấu hình PyInstaller cho VVVVVVPy

block_cipher = None

a = Analysis(
    ['vvvvvv.py'],
    pathex=['.'],
    binaries=[],
    datas=[
        ('assets/', 'assets/'),
        ('laboratory/', 'laboratory/'),
        ('spacestation/', 'spacestation/'),
        ('warpzone/', 'warpzone/'),
        ('levels.vvvvvv', '.'),
        ('records.vvvvvv', '.'),
        ('spritesheet.py', '.'),
        ('palette.py', '.'),
    ],
    hiddenimports=['pygame'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='VVVVVV',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,           # False = không hiện cửa sổ cmd đen khi chạy
    icon='assets/icon.png',  # Icon cho file .exe
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='VVVVVV',
)
