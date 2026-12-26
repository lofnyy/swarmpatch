# Tells PyInstaller to pack the library into the program.
from PyInstaller.utils.hooks import collect_dynamic_libs

binaries = collect_dynamic_libs("swarmpatch")
