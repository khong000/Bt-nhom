from datetime import datetime


def thong_tin_khach_hang(ten, nam_sinh, so_dien_thoai):
    """In ra thông tin khách hàng gồm tên, tuổi và số điện thoại.

    Args:
        ten (str): Tên khách hàng.
        nam_sinh (int): Năm sinh của khách hàng.
        so_dien_thoai (str): Số điện thoại của khách hàng.

    Returns:
        None: Hàm chỉ in thông tin ra màn hình, không trả về giá trị.
    """
    tuoi = datetime.now().year - nam_sinh
    print(f"Tên khách hàng: {ten} ({tuoi} tuổi)")
    print(f"Số điện thoại: {so_dien_thoai}")


def gioi_thieu_hang_the():
    """Hiển thị phí và mức giảm: hạng A 200.000 đồng/năm, giảm 25%; hạng B 100.000 đồng/năm, giảm 10%.

    Args:
        None: Hàm không nhận tham số đầu vào.

    Returns:
        None: Hàm chỉ in thông tin ra màn hình, không trả về giá trị.
    """
    print("Hạng A: phí 200.000 đồng/năm, giảm 25%")
    print("Hạng B: phí 100.000 đồng/năm, giảm 10%")

def chon_hang_the():
    """Nhận thông tin người dùng nhập lựa chọn hạng thẻ thành viên.

    Args:
        None: Hàm không nhận tham số đầu vào.

    Returns:
        str: Hạng thẻ thành viên người dùng nhập vào (viết hoa).
    """
    hang = input("Nhập hạng thẻ thành viên (A hoặc B): ").strip().upper()
    return hang


def bill_sau_khi_ap_dung_the(bill_truoc, hang):
    """Tính và trả về tổng bill sau khi áp dụng thẻ thành viên.

    Args:
        bill_truoc (float): Tổng bill trước khi áp dụng thẻ thành viên.
        hang (str): Hạng thẻ của khách hàng:
            - A: 200k / 1 năm, giảm 25% mỗi hóa đơn.
            - B: 100k / 1 năm, giảm 10% mỗi hóa đơn.

    Returns:
        float: Tổng bill sau khi áp dụng thẻ thành viên.
    """
    hang = hang.strip().upper()

    if hang == "A":
        bill_sau = bill_truoc * (1 - 0.25)
    elif hang == "B":
        bill_sau = bill_truoc * (1 - 0.10)
    else:
        print(f"Hạng thẻ '{hang}' không hợp lệ. Không áp dụng giảm giá.")
        bill_sau = bill_truoc

    return bill_sau

# NHẬP THÔNG TIN
ten = input("Nhập tên khách hàng: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_dien_thoai = input("Nhập số điện thoại: ")
bill_truoc = float(input("Nhập tổng bill trước khi giảm: "))
gioi_thieu_hang_the()
hang = chon_hang_the()

# TÍNH TOÁN VÀ IN TỔNG KẾT:
bill_sau = bill_sau_khi_ap_dung_the(bill_truoc, hang)

print("_" * 46)
thong_tin_khach_hang(ten, nam_sinh, so_dien_thoai)
print(f"Hạng thẻ thành viên: {hang}")
print(f"Tổng bill sau khi áp dụng thẻ: {bill_sau:,.0f} đồng")