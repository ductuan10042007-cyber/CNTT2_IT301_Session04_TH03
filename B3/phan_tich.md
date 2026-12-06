
# PHÂN TÍCH ZALOPAY WALLET HISTORY CLI

## 1. Mục tiêu

Xây dựng chương trình quản lý lịch sử giao dịch ví ZaloPay.

Mỗi giao dịch có cấu trúc:

[mã giao dịch, loại giao dịch, số tiền]

Trong đó:
- NAP: nạp tiền vào ví.
- CHI: chi tiền từ ví.

Số dư được tính theo công thức:

Số dư = Tổng tiền NAP - Tổng tiền CHI

Chương trình có hai phương pháp tính số dư:
- net_rec(): sử dụng đệ quy theo chỉ số.
- net_loop(): sử dụng vòng lặp.

Ngưỡng lựa chọn phương pháp:

RECURSION_SAFE = 500

Nếu số giao dịch không quá 500, chương trình dùng đệ quy.
Nếu số giao dịch lớn hơn 500, chương trình dùng vòng lặp.

Không tăng giới hạn đệ quy của Python.

## 2. Input và Output

### Chức năng 1: Xem số dư và khoản chi lớn nhất

Input:
- Danh sách giao dịch của người dùng.

Xử lý:
- Kiểm tra số lượng giao dịch.
- Nếu không quá 500 giao dịch, gọi net_rec().
- Nếu lớn hơn 500 giao dịch, gọi net_loop().
- Nếu lịch sử ngắn, tìm khoản chi lớn nhất bằng largest_spend().

Output:
- Số dư hiện tại.
- Phương pháp tính số dư.
- Số lượng giao dịch.
- Khoản chi lớn nhất nếu lịch sử không quá 500 giao dịch.

Trường hợp không có khoản chi:
- largest_spend() trả về None.

### Chức năng 2: Nạp hoặc chi

Input:
- Loại giao dịch: NAP hoặc CHI.
- Số tiền giao dịch.

Xử lý:
- Chuẩn hóa loại giao dịch thành chữ in hoa.
- Kiểm tra loại giao dịch.
- Kiểm tra số tiền phải là số nguyên dương.
- Tính số dư hiện tại.
- Nếu là CHI, kiểm tra số dư có đủ không.
- Sinh mã giao dịch tiếp theo.
- Thêm giao dịch vào cuối danh sách.

Output:
- Mã giao dịch mới.
- Số dư sau giao dịch.

Trường hợp chi vượt số dư:
- Không thêm giao dịch.
- In thông báo số dư không đủ.

Trường hợp chi đúng bằng số dư:
- Giao dịch được chấp nhận.
- Số dư sau giao dịch bằng 0.

### Chức năng 3: Nạp lịch sử dài

Input:
- Không cần nhập dữ liệu.

Xử lý:
- Gọi make_big_txs(20000).
- Thêm 20.000 giao dịch giả lập vào lịch sử hiện tại.

Output:
- Số giao dịch đã thêm.
- Tổng số giao dịch sau khi thêm.

### Chức năng 4: Đo đệ quy và vòng lặp

Input:
- Các kích thước lịch sử: 200, 400, 800.
- Số lượng 5.000 giao dịch để kiểm tra giới hạn đệ quy.

Xử lý:
- Dùng timeit đo thời gian thực thi.
- Mỗi phương pháp chạy 100 lần.
- Chia tổng thời gian cho 100 để lấy thời gian trung bình.
- Kiểm tra net_rec() với 5.000 giao dịch.

Output:
- Bảng thời gian đệ quy và vòng lặp.
- Kết quả kiểm tra RecursionError.

### Chức năng 5: Thoát

Output:

Cảm ơn quý khách. Hẹn gặp lại!

## 3. Phân tích đệ quy theo chỉ số

### 3.1. Hàm net_rec(txs, index)

Mục đích:
- Tính số dư bằng đệ quy.
- Không tạo list mới.
- Không sử dụng vòng lặp.

Trường hợp cơ sở:

Nếu index >= len(txs), trả về 0.

Bước đệ quy:

1. Lấy giao dịch tại vị trí index.
2. Nếu loại là NAP, số tiền được cộng.
3. Nếu loại là CHI, số tiền được trừ.
4. Gọi lại hàm với index + 1.

Công thức:

net_rec(txs, index) =
    current_amount + net_rec(txs, index + 1)

Trong đó:
- current_amount dương nếu là NAP.
- current_amount âm nếu là CHI.

### 3.2. Call stack với 3 giao dịch

Giả sử có 3 giao dịch:

T1 = [ZP001, NAP, 100000]
T2 = [ZP002, CHI, 30000]
T3 = [ZP003, NAP, 50000]

Chuỗi lời gọi:

net_rec(txs, 0)
    net_rec(txs, 1)
        net_rec(txs, 2)
            net_rec(txs, 3)

Khi index = 3, hàm trả về 0.

Quá trình trả kết quả:

net_rec(txs, 3) = 0

net_rec(txs, 2) = 50000 + 0 = 50000

net_rec(txs, 1) = -30000 + 50000 = 20000

net_rec(txs, 0) = 100000 + 20000 = 120000

Số dư cuối cùng là 120.000 đồng.

### 3.3. Số khung trên stack và Big-O

Với n giao dịch:
- Có n + 1 lần gọi hàm tính cả trường hợp cơ sở.
- Độ sâu stack tăng tuyến tính theo số giao dịch.
- Bộ nhớ phụ Big-O là O(n).

Khi hàm gọi chính nó, mỗi lần gọi tạo một khung thực thi mới trên call stack.

### 3.4. Vì sao 5.000 giao dịch gây RecursionError?

Python giới hạn độ sâu đệ quy để tránh tràn ngăn xếp.

Có thể xem giới hạn trên máy đang chạy bằng:

import sys
print(sys.getrecursionlimit())

Giá trị mặc định thường là 1000, nhưng có thể khác tùy môi trường.

Với 5.000 giao dịch, net_rec() cần khoảng 5.001 khung gọi. Số khung này vượt giới hạn nên Python phát sinh:

RecursionError: maximum recursion depth exceeded

Không nên khắc phục bằng cách tăng giới hạn đệ quy vì:
- Có nguy cơ tiêu thụ quá nhiều bộ nhớ stack.
- Có thể gây lỗi nghiêm trọng hơn nếu độ sâu tiếp tục tăng.
- Không phù hợp với lịch sử giao dịch lớn.
- Không giải quyết được nguyên nhân thiết kế.

## 4. Phân tích hàm largest_spend()

Mục đích:
- Tìm giao dịch CHI có số tiền lớn nhất.

Trường hợp cơ sở:
- Nếu đã duyệt hết danh sách, trả về giao dịch chi lớn nhất hiện có.
- Nếu không có giao dịch CHI, trả về None.

Bước đệ quy:
1. Lấy giao dịch tại index.
2. Nếu giao dịch là CHI, so sánh số tiền với khoản chi lớn nhất hiện tại.
3. Chỉ cập nhật khi số tiền mới lớn hơn.
4. Gọi hàm với index + 1.

Nếu hai khoản chi bằng nhau, hàm giữ khoản xuất hiện trước vì chỉ cập nhật khi lớn hơn, không cập nhật khi bằng nhau.

Độ phức tạp:
- Thời gian: O(n).
- Bộ nhớ phụ: O(n) do đệ quy.

## 5. Phân tích hàm net_loop()

Mục đích:
- Tính số dư bằng vòng lặp.

Cách hoạt động:
1. Khởi tạo số dư bằng 0.
2. Duyệt từng giao dịch.
3. NAP thì cộng tiền.
4. CHI thì trừ tiền.
5. Trả về số dư sau khi duyệt hết.

Độ phức tạp:
- Thời gian: O(n).
- Bộ nhớ phụ: O(1).

Vòng lặp không tạo thêm khung gọi hàm nên an toàn hơn khi lịch sử có hàng chục nghìn hoặc hàng trăm nghìn giao dịch.

## 6. Bảng đo hiệu năng

Chương trình sử dụng timeit để đo thời gian thực tế trên máy chạy bài.

Mỗi kích thước được chạy 100 lần. Thời gian trung bình được tính bằng:

Thời gian trung bình (ms) =
    Tổng thời gian (giây) * 1000 / 100

Bảng kết quả:

| Số giao dịch | Đệ quy (ms) | Vòng lặp (ms) |
|---:|---:|---:|
| 200 | Đo khi chạy | Đo khi chạy |
| 400 | Đo khi chạy | Đo khi chạy |
| 800 | Đo khi chạy | Đo khi chạy |

Không sử dụng số liệu mẫu của đề làm kết quả đo trên máy cá nhân.

### So sánh hai phương pháp

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | O(n) | O(n) |
| Bộ nhớ phụ | O(n) | O(1) |
| Stack | Tăng theo số giao dịch | Không tăng theo số giao dịch |
| Lịch sử ngắn | Phù hợp | Phù hợp |
| Lịch sử dài | Có thể RecursionError | An toàn hơn |
| Cách triển khai | Gọi lại chính hàm | Dùng vòng lặp |

Đệ quy thường có thêm chi phí gọi hàm và tạo khung stack. Vòng lặp thường tiết kiệm bộ nhớ hơn.

## 7. Luồng hoạt động chương trình

BẮT ĐẦU

1. Tạo danh sách 6 giao dịch mẫu.

2. Hiển thị menu.

3. Nhập lựa chọn.

Nếu chọn 1:
- Gọi balance().
- In số dư và phương pháp tính.
- Nếu lịch sử không quá 500 giao dịch, gọi largest_spend().

Nếu chọn 2:
- Nhập loại giao dịch.
- Nhập số tiền.
- Gọi add_tx().
- In kết quả hoặc thông báo lỗi.

Nếu chọn 3:
- Tạo 20.000 giao dịch giả lập.
- Thêm vào lịch sử hiện tại.

Nếu chọn 4:
- Gọi benchmark().
- In bảng thời gian.
- Gọi recursion_fails(5000).

Nếu chọn 5:
- In lời chào.
- Kết thúc chương trình.

Nếu nhập lựa chọn khác:
- In thông báo lỗi.
- Quay lại menu.

KẾT THÚC

## 8. Kết luận

Chương trình sử dụng hai phương pháp tính số dư:

- Đệ quy theo chỉ số cho lịch sử không quá 500 giao dịch.
- Vòng lặp cho lịch sử dài hơn 500 giao dịch.

Việc lựa chọn tự động giúp giữ được mục tiêu luyện tập đệ quy nhưng vẫn đảm bảo chương trình xử lý được lịch sử lớn.

Không cần tăng giới hạn đệ quy của Python.
