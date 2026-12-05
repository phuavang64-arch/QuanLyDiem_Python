# QUẢN LÝ ĐIỂM BẰNG PYTHON

## 1. Thông tin sinh viên

- Họ tên: Vàng A Phùa
- Mã sinh viên: 2400796
- Lớp: k4818-cntt1
- Học phần: Linux và lập trình mã nguồn mở
- Bài thực hành: Lập trình Python quản lý điểm sinh viên, quản lý mã nguồn bằng Git và GitHub

## 2. Giới thiệu

Chương trình đọc danh sách sinh viên từ tệp `data/sinhvien.csv`, tính điểm
trung bình của hai môn Python và Cơ sở dữ liệu (CSDL), xếp loại học lực cho
từng sinh viên, in kết quả ra màn hình và tìm sinh viên có điểm trung bình
cao nhất.

Công thức tính điểm trung bình:

```
Điểm trung bình = (Điểm Python + Điểm CSDL) / 2
```

Quy tắc xếp loại:

| Điểm trung bình       | Xếp loại     |
| --------------------- | ------------ |
| Từ 8,0 trở lên        | Gioi         |
| Từ 6,5 đến dưới 8,0   | Kha          |
| Từ 5,0 đến dưới 6,5   | Trung binh   |
| Dưới 5,0              | Yeu          |

Tên xếp loại trong chương trình (`Gioi`, `Kha`, `Trung binh`, `Yeu`) được
giữ đúng theo khung chương trình tham khảo và ví dụ kiểm tra trong đề bài.

## 3. Cấu trúc thư mục

```
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── result/
│   └── ketqua.txt
├── README.md
├── LICENSE
└── .gitignore
```

Các lệnh Linux đã sử dụng để tạo cấu trúc trên: `mkdir -p`, `cd`, `pwd`,
`touch`, `ls -R`, `cat`.

## 4. Dữ liệu mẫu

Tệp `data/sinhvien.csv`:

```
ma_sv,ho_ten,diem_python,diem_cSDL
SV01,Nguyen An,8.0,7.5
SV02,Tran Binh,6.5,7.0
SV03,Le Chi,9.0,9.5
SV04,Pham Dung,5.0,6.0
SV05,Hoang Giang,4.0,5.0
```

## 5. Cách chạy chương trình

Yêu cầu: Python 3 và Terminal. Tại thư mục gốc của dự án
(`QuanLyDiem_Python/`), chạy:

```
python3 src/main.py
```

Kết quả hiển thị:

```
SV01 Nguyen An 7.75 Kha
SV02 Tran Binh 6.75 Kha
SV03 Le Chi 9.25 Gioi
SV04 Pham Dung 5.5 Trung binh
SV05 Hoang Giang 4.5 Yeu
Sinh vien co diem cao nhat:
SV03 Le Chi 9.25
```

Kết quả này được lưu lại trong tệp `result/ketqua.txt`.

## 6. Kiểm tra chương trình (tests)

Tệp `tests/test_main.py` kiểm tra hai hàm `tinh_diem_tb()` và `xep_loai()`
bằng các câu lệnh `assert`, ví dụ:

```
assert tinh_diem_tb(8, 7) == 7.5
assert xep_loai(8.5) == "Gioi"
```

Chạy kiểm tra tại thư mục gốc dự án:

```
python3 tests/test_main.py
```

Kết quả: `Tất cả kiểm tra đều đạt.`

## 7. Quản lý mã nguồn bằng Git và GitHub

- Khởi tạo kho Git: `git init`
- Tệp `.gitignore` bỏ qua `__pycache__/`, `*.pyc` và `.DS_Store`
- Đưa tệp vào vùng staging: `git add .`
- Lưu phiên bản: `git commit -m "..."` (ít nhất 2 lần commit)
- Kiểm tra trạng thái: `git status`
- Xem lịch sử: `git log --oneline`
- Đẩy lên GitHub: `git push -u origin main`

Repository GitHub: https://github.com/phuavang64-arch/QuanLyDiem_Python
