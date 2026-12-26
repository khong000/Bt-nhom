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