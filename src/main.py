import csv
import os


def tinh_diem_tb(diem1, diem2):
    """Tính điểm trung bình của hai môn học."""
    return (diem1 + diem2) / 2


def xep_loai(diem_tb):
    """Xếp loại học lực theo điểm trung bình."""
    if diem_tb >= 8:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5:
        return "Trung binh"
    else:
        return "Yeu"


def main():
    # Đọc file CSV. Ưu tiên đường dẫn data/sinhvien.csv khi chạy
    # từ thư mục gốc dự án bằng lệnh: python3 src/main.py
    duong_dan_csv = "data/sinhvien.csv"
    if not os.path.exists(duong_dan_csv):
        thu_muc_goc = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
        duong_dan_csv = os.path.join(thu_muc_goc, "data", "sinhvien.csv")

    # Doc file CSV
    with open(duong_dan_csv, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        danh_sach = []

        for dong in reader:
            ma = dong["ma_sv"]
            ten = dong["ho_ten"]
            diem1 = float(dong["diem_python"])
            diem2 = float(dong["diem_cSDL"])

            diem_tb = tinh_diem_tb(diem1, diem2)
            loai = xep_loai(diem_tb)

            sinh_vien = [ma, ten, diem_tb, loai]
            danh_sach.append(sinh_vien)

    # Hien thi danh sach
    for sv in danh_sach:
        print(sv[0], sv[1], round(sv[2], 2), sv[3])

    # Tim sinh vien co diem cao nhat
    diem_cao_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv[2] > diem_cao_nhat[2]:
            diem_cao_nhat = sv

    print("Sinh vien co diem cao nhat:")
    print(diem_cao_nhat[0], diem_cao_nhat[1],
          round(diem_cao_nhat[2], 2))


if __name__ == "__main__":
    main()
