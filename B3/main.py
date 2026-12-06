
from vi_dien_tu import (
    make_txs,
    make_big_txs,
    net_rec,
    net_loop,
    largest_spend,
    add_tx,
    balance,
    benchmark,
    recursion_fails
)


def format_money(amount):
    return f"{amount:,}".replace(",", ".")


def show_menu():
    print("\n===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def show_balance(txs):
    current_balance, method = balance(txs)
    transaction_count = len(txs)

    print(
        f"Số dư: {format_money(current_balance)}đ "
        f"(tính bằng {method}, {transaction_count} giao dịch)"
    )

    if transaction_count <= 500:
        largest = largest_spend(txs)

        if largest is None:
            print("Không có khoản chi nào.")
        else:
            code, tx_type, amount = largest
            print(f"Khoản chi lớn nhất: {code} {format_money(amount)}đ")


def handle_add_tx(txs):
    tx_type = input("Loại (NAP/CHI): ").strip()
    amount_text = input("Số tiền (đồng): ").strip()

    try:
        amount = int(amount_text)
    except ValueError:
        print("Lỗi: Số tiền phải là số nguyên dương.")
        return

    success, code, new_balance, message = add_tx(txs, tx_type, amount)

    if not success:
        print(message)
        return

    print(
        f"Đã ghi {code}. "
        f"Số dư: {format_money(new_balance)}đ"
    )


def load_big_history(txs):
    big_transactions = make_big_txs(20000)
    txs.extend(big_transactions)

    print(f"Đã nạp thêm {len(big_transactions)} giao dịch giả lập.")
    print(f"Tổng số giao dịch: {len(txs)}")


def show_benchmark():
    results = benchmark()

    print("n | đệ quy (ms) | vòng lặp (ms)")

    for n, recursive_ms, loop_ms in results:
        print(f"{n} | {recursive_ms:.3f} | {loop_ms:.3f}")

    if recursion_fails(5000):
        print("Đệ quy với 5000 giao dịch: gặp RecursionError")
    else:
        print("Đệ quy với 5000 giao dịch: không gặp RecursionError")


def main():
    txs = make_txs()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_balance(txs)

        elif choice == "2":
            handle_add_tx(txs)

        elif choice == "3":
            load_big_history(txs)

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
