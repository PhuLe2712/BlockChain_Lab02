
import ctypes
import ctypes.util
import os
import pathlib
import sys

# Workaround OpenSSL DLL for Python 3.14 on Windows
dll_dir = pathlib.Path(sys.base_prefix) / "DLLs"
dll_handle = os.add_dll_directory(str(dll_dir))
crypto_dll = str(dll_dir / "libcrypto-3-x64.dll")

original_find_library = ctypes.util.find_library
ctypes.util.find_library = lambda name: (
    crypto_dll
    if name in ("ssl.35", "ssl", "libeay32", "libcrypto")
    else original_find_library(name)
)

import re
from bitcoin import SelectParams
from bitcoin.wallet import CBitcoinSecret, P2SHBitcoinAddress, P2PKHBitcoinAddress
from bitcoin.core import (
    CMutableTransaction,
    CMutableTxIn,
    CMutableTxOut,
    COutPoint,
    lx,
    b2x,
    b2lx,
)
from bitcoin.core.script import (
    CScript,
    OP_0,
    OP_2,
    OP_CHECKMULTISIG,
    SignatureHash,
    SIGHASH_ALL,
)

from bitcoin.core.scripteval import (
    VerifyScript,
    SCRIPT_VERIFY_P2SH,
)

SelectParams("testnet")

# 1. Read two WIF private keys
key_values = {}

with open("private_keys.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if "=" not in line:
            continue

        name, value = line.split("=", 1)
        key_values[name.strip()] = value.strip()

if "PRIVATE_KEY_1" not in key_values or "PRIVATE_KEY_2" not in key_values:
    raise ValueError("Không tìm thấy đủ hai private key")

keys = [
    CBitcoinSecret(key_values["PRIVATE_KEY_1"]),
    CBitcoinSecret(key_values["PRIVATE_KEY_2"]),
]

# 2. Check public keys and their order
expected_pubkeys = [
    "03be3bea69b892887123a72fede9bf85781082b5c01d86608432943048ceedd3d7",
    "03f0828c9f14ad70db809cca15188c9336eae42f3d2327a6896c76a82195330254",
]

actual_pubkeys = [bytes(key.pub).hex() for key in keys]

if actual_pubkeys != expected_pubkeys:
    raise ValueError(
        "Public key không khớp redeem script. Dừng giao dịch."
    )

# 3. Rebuild 2-of-2 redeem script
redeem_script = CScript([
    OP_2,
    keys[0].pub,
    keys[1].pub,
    OP_2,
    OP_CHECKMULTISIG,
])

MULTISIG_ADDRESS = "2N9Lv4yVtWc3fjiF4DZeFEvxVy3vHmuQBaY"
derived_address = str(
    P2SHBitcoinAddress.from_redeemScript(redeem_script)
)

if derived_address != MULTISIG_ADDRESS:
    raise ValueError("Địa chỉ multisig không khớp")

# 4. UTXO confirmed on Bitcoin Testnet4
TXID = "c7c22d7744673dc469daaa5ef1ff1618b1ccbb5ca54675a3850b319380845e86"
VOUT = 1
INPUT_VALUE = 70000

# 5. Recipient address
RECIPIENT_ADDRESS = "mswK1sujbqiXWLFS2whHZFjLQms7f2ANcf"
recipient = P2PKHBitcoinAddress(RECIPIENT_ADDRESS)

# Fee: 1,000 sat
FEE = 1000
OUTPUT_VALUE = INPUT_VALUE - FEE

if OUTPUT_VALUE <= 0:
    raise ValueError("Giá trị output không hợp lệ")

# 6. Create unsigned transaction
txin = CMutableTxIn(
    COutPoint(lx(TXID), VOUT)
)

txout = CMutableTxOut(
    OUTPUT_VALUE,
    recipient.to_scriptPubKey()
)

tx = CMutableTransaction(
    [txin],
    [txout]
)

# 7. Sign with both private keys
sighash = SignatureHash(
    redeem_script,
    tx,
    0,
    SIGHASH_ALL
)

sig1 = keys[0].sign(sighash) + bytes([SIGHASH_ALL])
sig2 = keys[1].sign(sighash) + bytes([SIGHASH_ALL])

# CHECKMULTISIG requires an initial OP_0
tx.vin[0].scriptSig = CScript([
    OP_0,
    sig1,
    sig2,
    redeem_script,
])

# 8. Verify P2SH multisig script locally
prevout_script = P2SHBitcoinAddress(
    MULTISIG_ADDRESS
).to_scriptPubKey()

VerifyScript(
    tx.vin[0].scriptSig,
    prevout_script,
    tx,
    0,
    (SCRIPT_VERIFY_P2SH,),
)

print("MULTISIG SCRIPT: VERIFIED")
print("Both signatures: VERIFIED")
print("Input:", INPUT_VALUE, "sat")
print("Recipient:", RECIPIENT_ADDRESS)
print("Output:", OUTPUT_VALUE, "sat")
print("Fee:", FEE, "sat")

# 9. Save raw transaction. Do NOT broadcast automatically.
raw_hex = b2x(tx.serialize())
txid = b2lx(tx.GetTxid())

with open("spend_raw.hex", "w", encoding="utf-8") as f:
    f.write(raw_hex)

print("Transaction ID:", txid)
print("Raw transaction saved to spend_raw.hex")
print("NOT BROADCASTED")
