# bt-nhom

Thành viên:

- Lê Văn Kiên, MSV: 261021007231
- Nguyễn Vũ Minh Hiếu, MSV: 261021004825

| Hàm                        | Đầu vào                      | Đầu ra                                           |
| -------------------------- | ---------------------------- | ------------------------------------------------ |
| `thong_tin_khach_hang`     | tên, năm sinh, số điện thoại | In tên, tuổi, số điện thoại                      |
| `gioi_thieu_hang_the`      | không có                     | In phí và mức giảm của hạng A, B                 |
| `chon_hang_the`            | hạng thẻ nhập từ bàn phím    | Trả về hạng thẻ viết hoa                         |
| `bill_sau_khi_ap_dung_the` | tiền hóa đơn, hạng thẻ       | Trả về số tiền sau giảm (A giảm 25%, B giảm 10%) |

thuc_hanh_8.py (Chương trình chính)
├── 1. thong_tin_khach_hang() -> Nhập & xử lý thông tin khách hàng
├── 2. gioi_thieu_hang_the() -> Giới thiệu các hạng thẻ thành viên
│ └── chon_hang_the() -> (Hàm lồng) Nhận lựa chọn hạng thẻ
└── 3. bill_sau_khi_ap_dung_the() -> Tính ưu đãi & in hóa đơn cuối cùng
