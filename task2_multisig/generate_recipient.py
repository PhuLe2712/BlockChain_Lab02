
import ctypes
import ctypes.util
import os
import pathlib
import sys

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
from bitcoin.wallet import CBitcoinSecret, P2PKHBitcoinAddress

SelectParams("testnet")

private_key = CBitcoinSecret.from_secret_bytes(os.urandom(32))
address = P2PKHBitcoinAddress.from_pubkey(private_key.pub)

with open("recipient_private_key.txt", "w") as f:
    f.write(str(private_key))

with open("recipient_address.txt", "w") as f:
    f.write(str(address))

print("Recipient address:", address)
print("Private key saved to recipient_private_key.txt")
