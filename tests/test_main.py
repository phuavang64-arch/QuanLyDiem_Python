import os
import sys

# Thêm thư mục src vào đường dẫn để import được các hàm trong main.py
sys.path.insert(
    0,
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"),
)

from main import tinh_diem_tb, xep_loai


def test_tinh_diem_tb():
    assert tinh_diem_tb(8, 7) == 7.5
    assert tinh_diem_tb(9.0, 9.5) == 9.25
    assert tinh_diem_tb(8.0, 7.5) == 7.75
    assert tinh_diem_tb(4.0, 5.0) == 4.5


def test_xep_loai():
    assert xep_loai(8.5) == "Gioi"
    assert xep_loai(8.0) == "Gioi"
    assert xep_loai(7.75) == "Kha"
    assert xep_loai(6.5) == "Kha"
    assert xep_loai(5.5) == "Trung binh"
    assert xep_loai(4.5) == "Yeu"


if __name__ == "__main__":
    test_tinh_diem_tb()
    test_xep_loai()
    print("Tất cả kiểm tra đều đạt.")
