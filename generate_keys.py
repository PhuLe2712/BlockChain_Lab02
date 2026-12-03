
import ctypes
import ctypes.util
import os
import pathlib
import sys

# Nạp OpenSSL DLL trên Windows
dll_dir = pathlib.Path(sys.base_prefix) / "DLLs"
dll_handle = os.add_dll_directory(str(dll_dir))

crypto_dll = str(dll_dir / "libcrypto-3-x64.dll")
original_find_library = ctypes.util.find_library

ctypes.util.find_library = lambda name: (
    crypto_dll
    if name in ("ssl.35", "ssl", "libeay32", "libcrypto")
    else original_find_library(name)
)

from bitcoin import SelectParams
from bitcoin.wallet import CBitcoinSecret

# Sử dụng Bitcoin Testnet
SelectParams("testnet")

# Tạo hai khóa riêng biệt
private_key_1 = CBitcoinSecret.from_secret_bytes(os.urandom(32))
private_key_2 = CBitcoinSecret.from_secret_bytes(os.urandom(32))

# Lấy public key
public_key_1 = private_key_1.pub
public_key_2 = private_key_2.pub

print("=== MULTISIG 2-OF-2 KEYS ===")
print("Public Key 1:", public_key_1.hex())
print("Public Key 2:", public_key_2.hex())

# Chỉ lưu private key ở máy local
with open("private_keys.txt", "w", encoding="utf-8") as f:
    f.write(f"PRIVATE_KEY_1={private_key_1}\n")
    f.write(f"PRIVATE_KEY_2={private_key_2}\n")

print("\nPrivate keys saved to private_keys.txt")
print("DO NOT SHARE private_keys.txt")
