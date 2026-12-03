# BlockChain_Lab02
# TASK 2 – MULTISIGNATURE TRANSACTIONS (2-OF-2)

## 1. Hướng dẫn chạy Task 2

### 1.1. Yêu cầu môi trường

- Windows 11.
- Python 3.14.3.
- Thư viện `python-bitcoinlib` phiên bản 0.12.2.
- Kết nối Internet để truy cập Bitcoin Testnet4.

### 1.2. Cài đặt môi trường

Mở PowerShell tại thư mục `task2_multisig`, sau đó thực hiện:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install python-bitcoinlib==0.12.2
```

### 1.3. Thực hiện chương trình

**Bước 1: Tạo Multisig 2-of-2**

```powershell
python .\create_multisig.py
```

Chương trình tạo redeem script từ hai public key và sinh địa chỉ P2SH Multisig trên Testnet.

Kết quả:
- Redeem script được tạo thành công.
- Địa chỉ Multisig: `2N9Lv4yVtWc3fjiF4DZeFEvxVy3vHmuQBaY`
- Redeem script được lưu trong `redeem_script.hex`.
- Địa chỉ được lưu trong `multisig_address.txt`.

**Bước 2: Nạp tiền vào địa chỉ Multisig**

Sử dụng Bitcoin Testnet4 Faucet để gửi testnet BTC đến địa chỉ:

`2N9Lv4yVtWc3fjiF4DZeFEvxVy3vHmuQBaY`

Giao dịch nạp tiền được xác nhận trên blockchain.

**Bước 3: Tạo và ký giao dịch chi tiêu**

```powershell
python .\spend_multisig.py
```

Chương trình thực hiện:
- Đọc hai private key từ file cục bộ.
- Kiểm tra public key tương ứng.
- Tạo giao dịch chi tiêu UTXO.
- Ký giao dịch bằng cả hai private key.
- Xác minh redeem script và hai chữ ký bằng `VerifyScript`.
- Lưu giao dịch đã ký vào `spend_raw.hex`.

**Lưu ý:** Chương trình tạo giao dịch và xác minh chữ ký, không tự động broadcast. Giao dịch thành công được broadcast riêng lên Bitcoin Testnet4 bằng raw transaction tương ứng.

## 2. Redeem Script và địa chỉ Multisig

### 2.1. Redeem Script

Sử dụng cấu trúc Bitcoin Script 2-of-2:

```text
OP_2 <Public Key 1> <Public Key 2> OP_2 OP_CHECKMULTISIG
```

Redeem script dạng hexadecimal:

```text
522103be3bea69b892887123a72fede9bf85781082b5c01d86608432943048ceedd3d72103f0828c9f14ad70db809cca15188c9336eae42f3d2327a6896c76a8219533025452ae
```

Địa chỉ P2SH Multisig Testnet:

```text
2N9Lv4yVtWc3fjiF4DZeFEvxVy3vHmuQBaY
```

### 2.2. Ý nghĩa

Đây là ví Multisig 2-of-2, yêu cầu cả hai private key tương ứng với hai public key phải cùng ký giao dịch thì mới có thể chi tiêu số tiền đã khóa trong địa chỉ Multisig.

## 3. Kết quả giao dịch

### 3.1. Giao dịch nạp tiền (Funding Transaction)

- TXID:

```text
c7c22d7744673dc469daaa5ef1ff1618b1ccbb5ca54675a3850b319380845e86
```

- Địa chỉ nhận: `2N9Lv4yVtWc3fjiF4DZeFEvxVy3vHmuQBaY`
- Số tiền nhận: 70.000 sat.
- Trạng thái: Đã xác nhận trên Bitcoin Testnet4.

### 3.2. Giao dịch chi tiêu (Spending Transaction)

- TXID:

```text
023aa14c7542b07d2d1fd78225775831419d54dc57d9ea06388a7f735a3cf7d4
```

- UTXO đầu vào: 70.000 sat.
- Địa chỉ nhận: `mswK1sujbqiXWLFS2whHZFjLQms7f2ANcf`
- Số tiền đầu ra: 69.000 sat.
- Phí giao dịch: 1.000 sat.
- Trạng thái: Đã xác nhận trên Bitcoin Testnet4.

### 3.3. Tổng hợp kết quả

| Nội dung | Kết quả |
|---|---|
| Tạo redeem script 2-of-2 | Thành công |
| Tạo địa chỉ P2SH Multisig | Thành công |
| Nạp tiền vào Multisig | 70.000 sat |
| Xác minh redeem script | Thành công |
| Xác minh hai chữ ký | Thành công |
| Chi tiêu UTXO | Thành công |
| Số tiền người nhận nhận được | 69.000 sat |
| Phí giao dịch | 1.000 sat |

## 4. Ảnh minh chứng giao dịch

Các ảnh minh chứng được sắp xếp theo trình tự thực hiện:

1. `01_multisig_creation.png`: Kết quả chạy chương trình tạo redeem script và địa chỉ Multisig.
2. `02_faucet_funding.png`: Giao dịch Faucet nạp 70.000 sat vào địa chỉ Multisig.
3. `03_multisig_signing.png`: Kết quả xác minh redeem script và hai chữ ký.
4. `04_multisig_spending.png`: Giao dịch chi tiêu 69.000 sat đã được xác nhận trên blockchain.

**Lưu ý:** Ảnh `03_multisig_signing.png` thể hiện giao dịch được tạo và xác minh chữ ký nhưng chưa broadcast. TXID trong ảnh này không phải TXID giao dịch chi tiêu thành công. TXID chính xác của giao dịch đã xác nhận là `023aa14c...`, được thể hiện trong ảnh `04_multisig_spending.png`.

## 5. Các lỗi gặp phải và cách xử lý

### 5.1. Lỗi môi trường OpenSSL khi chạy chương trình

**Nguyên nhân:** Python không tìm thấy thư viện OpenSSL DLL cần thiết khi thực hiện các thao tác mật mã.

**Cách xử lý:** Bổ sung cấu hình tìm kiếm DLL trong Python bằng `os.add_dll_directory()` và điều chỉnh `ctypes.util.find_library` để trỏ đến `libcrypto-3-x64.dll` trong thư mục DLL của Python.

### 5.2. Lỗi broadcast giao dịch do sử dụng lại UTXO

**Thông báo lỗi:**

```text
sendrawtransaction RPC error -25: bad-txns-inputs-missingorspent
```

**Nguyên nhân:** Giao dịch đầu tiên đã sử dụng UTXO 70.000 sat và được xác nhận trên blockchain. Khi tạo một giao dịch mới sử dụng lại UTXO này, mạng lưới từ chối vì đầu vào đã bị tiêu.

**Cách xử lý:** Kiểm tra trạng thái giao dịch trên Blockstream Testnet4 Explorer và xác nhận UTXO đã được sử dụng bởi giao dịch thành công có TXID `023aa14c...`. Không tiếp tục broadcast giao dịch thứ hai sử dụng cùng UTXO.

### 5.3. Lỗi giao dịch thay thế không đủ phí

**Thông báo lỗi:**

```text
insufficient fee, rejecting replacement
```

**Nguyên nhân:** Giao dịch mới sử dụng cùng đầu vào với giao dịch trước nhưng mức phí không đáp ứng yêu cầu thay thế giao dịch (Replace-By-Fee).

**Cách xử lý:** Không tiếp tục broadcast giao dịch thay thế vì giao dịch ban đầu đã được xác nhận. Sử dụng TXID của giao dịch thành công để ghi nhận kết quả.

## 6. Mô tả Multisig, quy trình thực hiện và kết quả

Multisignature (Multisig) là cơ chế yêu cầu nhiều chữ ký hợp lệ để cho phép chi tiêu Bitcoin. Trong bài thực hành này, nhóm triển khai mô hình 2-of-2, nghĩa là cần cả hai chữ ký tương ứng với hai public key được khai báo trong redeem script.

Quy trình thực hiện bắt đầu bằng việc tạo hai cặp khóa và sử dụng hai public key để xây dựng redeem script với cấu trúc `OP_2 <Public Key 1> <Public Key 2> OP_2 OP_CHECKMULTISIG`. Từ redeem script, chương trình tạo địa chỉ P2SH Multisig trên Bitcoin Testnet4.

Tiếp theo, nhóm sử dụng Testnet Faucet để nạp 70.000 sat vào địa chỉ Multisig. Sau khi có UTXO, chương trình tạo giao dịch chi tiêu và sử dụng cả hai private key để ký. Chương trình kiểm tra tính hợp lệ của redeem script và hai chữ ký bằng `VerifyScript`.

Giao dịch sau đó được broadcast lên Bitcoin Testnet4 và được xác nhận trong block. Kết quả cuối cùng, 69.000 sat được chuyển đến địa chỉ người nhận và 1.000 sat được sử dụng làm phí giao dịch.

Qua bài thực hành, nhóm kiểm chứng được cơ chế khóa và chi tiêu Bitcoin bằng nhiều chữ ký. Multisig tăng cường bảo mật vì một khóa riêng lẻ không thể tự mình chi tiêu số tiền được khóa theo điều kiện 2-of-2. Tuy nhiên, mô hình này cũng có hạn chế: nếu một trong hai private key bị mất hoặc không thể truy cập, giao dịch sẽ không thể được thực hiện; đồng thời, việc phối hợp nhiều bên ký giao dịch làm tăng độ phức tạp trong quản lý khóa và vận hành.

**Kết luận:** Nhóm đã triển khai thành công giao dịch Multisig 2-of-2 trên Bitcoin Testnet4, từ bước tạo redeem script, nạp tiền, ký giao dịch đến broadcast và xác nhận giao dịch trên blockchain.
