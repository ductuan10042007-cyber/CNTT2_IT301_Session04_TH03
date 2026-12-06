
import subprocess
import sys

from vi_dien_tu import (
    RECURSION_SAFE,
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


def test_sample_balance():
    txs = make_txs()

    assert len(txs) == 6
    assert net_rec(txs) == 411000
    assert net_loop(txs) == 411000

    result, method = balance(txs)

    assert result == 411000
    assert method == "đệ quy"

    print("Mục 1: Kiểm tra dữ liệu mẫu và số dư thành công.")


def test_recursive_index():
    txs = make_txs()

    assert net_rec(txs, 0) == 411000
    assert net_rec([], 0) == 0

    print("Mục 2: Kiểm tra đệ quy theo chỉ số thành công.")


def test_loop_and_long_history():
    txs = make_big_txs(100000)

    assert len(txs) == 100000
    assert net_loop(txs) == 25000000

    result, method = balance(txs)

    assert result == 25000000
    assert method == "vòng lặp"

    print("Mục 3: Kiểm tra lịch sử 100.000 giao dịch thành công.")


def test_largest_spend():
    txs = [
        ["ZP001", "NAP", 500000],
        ["ZP002", "CHI", 100000],
        ["ZP003", "CHI", 120000],
        ["ZP004", "CHI", 120000]
    ]

    result = largest_spend(txs)

    assert result == ["ZP003", "CHI", 120000]
    assert largest_spend([["ZP001", "NAP", 10000]]) is None
    assert largest_spend([]) is None

    print("Mục 4: Kiểm tra khoản chi lớn nhất thành công.")


def test_add_tx():
    txs = make_txs()

    success, code, new_balance, message = add_tx(txs, "CHI", 150000)

    assert success is True
    assert code == "ZP007"
    assert new_balance == 261000
    assert message == ""

    success, code, new_balance, message = add_tx(txs, "CHI", 999999)

    assert success is False
    assert "Lỗi: Số dư không đủ: còn 261.000đ" == message

    success, code, new_balance, message = add_tx(txs, "NAP", 100000)

    assert success is True
    assert new_balance == 361000

    success, code, new_balance, message = add_tx(txs, "ABC", 10000)

    assert success is False
    assert code is None

    success, code, new_balance, message = add_tx(txs, "NAP", 0)

    assert success is False
    assert code is None

    print("Mục 5: Kiểm tra thêm giao dịch và dữ liệu sai thành công.")


def test_benchmark_and_recursion_limit():
    results = benchmark()

    assert len(results) == 3
    assert [item[0] for item in results] == [200, 400, 800]

    assert recursion_fails(5000) is True

    print("Mục 6: Kiểm tra benchmark và RecursionError thành công.")


def test_main_cli():
    user_input = "\n".join([
        "1",
        "2",
        "chi",
        "150000",
        "2",
        "CHI",
        "999999",
        "2",
        "ABC",
        "10000",
        "2",
        "NAP",
        "abc",
        "3",
        "1",
        "4",
        "8",
        "5"
    ])

    result = subprocess.run(
        [sys.executable, "main.py"],
        input=user_input,
        text=True,
        capture_output=True,
        timeout=30
    )

    output = result.stdout

    assert result.returncode == 0
    assert "Số dư: 411.000đ (tính bằng đệ quy, 6 giao dịch)" in output
    assert "Khoản chi lớn nhất: ZP003 120.000đ" in output
    assert "Đã ghi ZP007. Số dư: 261.000đ" in output
    assert "Lỗi: Số dư không đủ: còn 261.000đ" in output
    assert "Lỗi: Loại giao dịch phải là NAP hoặc CHI." in output
    assert "Lỗi: Số tiền phải là số nguyên dương." in output
    assert "Đã nạp thêm 20000 giao dịch giả lập." in output
    assert "tính bằng vòng lặp" in output
    assert "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." in output
    assert "Cảm ơn quý khách. Hẹn gặp lại!" in output

    print("Mục 7: Kiểm tra menu main.py thành công.")


def run_tests():
    test_sample_balance()
    test_recursive_index()
    test_loop_and_long_history()
    test_largest_spend()
    test_add_tx()
    test_benchmark_and_recursion_limit()
    test_main_cli()

    print("\nTẤT CẢ 7 MỤC KIỂM TRA ĐÃ THÀNH CÔNG.")


if __name__ == "__main__":
    run_tests()
