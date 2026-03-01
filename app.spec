# -*- mode: python ; coding: utf-8 -*-
import os
from PyInstaller.utils.hooks import collect_data_files,collect_submodules,collect_dynamic_libs
import sys

current_dir = os.getcwd()

additional_modules = []
for root, dirs, files in os.walk(current_dir):
    for file in files:
        if file.endswith('.py') and file != 'app.py':
            rel_path = os.path.relpath(os.path.join(root, file), current_dir)
            additional_modules.append(rel_path)
data_files = []

for module in additional_modules:
    dest_dir = os.path.dirname(module) if os.path.dirname(module) else '.'
    data_files.append((module, dest_dir))

data_dir = os.path.join(current_dir, 'templates')
if os.path.exists(data_dir):
    for root, dirs, files in os.walk(data_dir):
        for file in files:
            src_file = os.path.join(root, file)
            rel_path = os.path.relpath(root, current_dir)
            data_files.append((src_file, rel_path))

data_files.append((os.path.join(sys.prefix, 'Lib/site-packages/flask_bootstrap/templates/bootstrap5'), 
         'flask_bootstrap/templates/bootstrap5'))
data_files.append((os.path.join(sys.prefix, 'Lib/site-packages/pygal/css'), 
         'pygal/css'))


a = Analysis(
    ['app.py'],
    pathex=[str(current_dir)],
    binaries=[],
    datas=data_files,
    hiddenimports=[
        "code_generate",
        "forms",
        "database",
        "comtypes",
        "comtypes.client",
        "comtypes.client._events",
        "comtype.client._codegen",
        "comtype.client.dynamic",
        "comtypes.persist"
    ],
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
    [],
    exclude_binaries=True,
    name='app',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='app',
)
