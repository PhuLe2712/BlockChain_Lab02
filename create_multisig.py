
import ctypes
import ctypes.util
import os
import pathlib
import sys

# Load OpenSSL DLL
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
from bitcoin.wallet import P2SHBitcoinAddress
from bitcoin.core.script import CScript, OP_2, OP_CHECKMULTISIG

# Sử dụng Bitcoin Testnet
SelectParams("testnet")

# Hai public key đã tạo ở bước trước
pubkey1 = bytes.fromhex(
    "03be3bea69b892887123a72fede9bf85781082b5c01d86608432943048ceedd3d7"
)

pubkey2 = bytes.fromhex(
    "03f0828c9f14ad70db809cca15188c9336eae42f3d2327a6896c76a82195330254"
)

# Tạo Redeem Script 2-of-2
redeem_script = CScript([
    OP_2,
    pubkey1,
    pubkey2,
    OP_2,
    OP_CHECKMULTISIG
])

# Tạo địa chỉ P2SH từ Redeem Script
address = P2SHBitcoinAddress.from_redeemScript(redeem_script)

print("=== MULTISIG 2-OF-2 ===")
print("Redeem Script (hex):", redeem_script.hex())
print("P2SH Testnet Address:", address)

# Lưu kết quả
with open("redeem_script.hex", "w", encoding="utf-8") as f:
    f.write(redeem_script.hex())

with open("multisig_address.txt", "w", encoding="utf-8") as f:
    f.write(str(address))

print("\nSaved redeem_script.hex")
print("Saved multisig_address.txt")
