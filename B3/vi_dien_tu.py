
import timeit


RECURSION_SAFE = 500


def make_txs():
    """Tạo 6 giao dịch mẫu có số dư 411.000 đồng."""
    return [
        ["ZP001", "NAP", 500000],
        ["ZP002", "NAP", 31000],
        ["ZP003", "CHI", 120000],
        ["ZP004", "NAP", 100000],
        ["ZP005", "CHI", 50000],
        ["ZP006", "CHI", 50000]
    ]


def make_big_txs(n):
    """Tạo n giao dịch giả lập để kiểm tra lịch sử dài."""
    transactions = []

    for index in range(n):
        code = f"ZP{index + 1:06d}"

        if index % 2 == 0:
            transactions.append([code, "NAP", 1000])
        else:
            transactions.append([code, "CHI", 500])

    return transactions


def net_rec(txs, index=0):
    """Tính số dư bằng đệ quy theo chỉ số, không cắt list."""
    if index >= len(txs):
        return 0

    code, tx_type, amount = txs[index]

    if tx_type == "NAP":
        current_amount = amount
    else:
        current_amount = -amount

    return current_amount + net_rec(txs, index + 1)


def net_loop(txs):
    """Tính số dư bằng vòng lặp."""
    balance = 0

    for code, tx_type, amount in txs:
        if tx_type == "NAP":
            balance += amount
        elif tx_type == "CHI":
            balance -= amount

    return balance


def largest_spend(txs, index=0, largest=None):
    """Tìm khoản chi lớn nhất bằng đệ quy theo chỉ số."""
    if index >= len(txs):
        return largest

    transaction = txs[index]
    code, tx_type, amount = transaction

    if tx_type == "CHI":
        if largest is None or amount > largest[2]:
            largest = transaction

    return largest_spend(txs, index + 1, largest)


def add_tx(txs, tx_type, amount):
    """
    Thêm giao dịch mới.

    Kết quả trả về:
    (True, mã giao dịch, số dư mới, thông báo)
    hoặc
    (False, None, số dư hiện tại, thông báo lỗi).
    """
    if not isinstance(tx_type, str):
        return False, None, net_loop(txs), "Lỗi: Loại giao dịch phải là NAP hoặc CHI."

    tx_type = tx_type.strip().upper()

    if tx_type not in ("NAP", "CHI"):
        return False, None, net_loop(txs), "Lỗi: Loại giao dịch phải là NAP hoặc CHI."

    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
        return False, None, net_loop(txs), "Lỗi: Số tiền phải là số nguyên dương."

    current_balance = net_loop(txs)

    if tx_type == "CHI" and amount > current_balance:
        return (
            False,
            None,
            current_balance,
            f"Lỗi: Số dư không đủ: còn {current_balance:,}đ".replace(",", ".")
        )

    next_number = len(txs) + 1
    code = f"ZP{next_number:03d}"

    txs.append([code, tx_type, amount])

    new_balance = current_balance + amount if tx_type == "NAP" else current_balance - amount

    return True, code, new_balance, ""


def balance(txs):
    """Tự chọn cách tính số dư theo số lượng giao dịch."""
    transaction_count = len(txs)

    if transaction_count <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"

    return net_loop(txs), "vòng lặp"


def benchmark():
    """Đo thời gian thực thi của hai phương pháp."""
    results = []

    for n in (200, 400, 800):
        transactions = make_big_txs(n)

        recursive_time = timeit.timeit(
            lambda: net_rec(transactions),
            number=100
        )

        loop_time = timeit.timeit(
            lambda: net_loop(transactions),
            number=100
        )

        recursive_ms = recursive_time * 1000 / 100
        loop_ms = loop_time * 1000 / 100

        results.append((n, recursive_ms, loop_ms))

    return results


def recursion_fails(n):
    """Kiểm tra đệ quy có vượt giới hạn Python hay không."""
    transactions = make_big_txs(n)

    try:
        net_rec(transactions)
        return False
    except RecursionError:
        return True
