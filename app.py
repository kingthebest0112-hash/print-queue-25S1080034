
# mã sinh viên số cuối là 4 
# Giá in: 200 x (4 + 1) = 1000
GIA_TRANG = 1000

# Số trang tối đa của một lệnh in
TRANG_TOI_DA = 20

# Số giấy còn trong máy
giay_con = 30

# Hàng đợi in theo thứ tự gửi
hang_doi = []

def gui_lenh_in(ma_sv, so_trang):
    """Thêm lệnh in hợp lệ vào cuối hàng đợi."""
    # Kiểm tra số trang hợp lệ
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False

    # Kiểm tra sinh viên đã có lệnh in đang chờ hay chưa
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False

    # Thêm lệnh in vào cuối hàng đợi
    hang_doi.append({
        "ma_sv": ma_sv,
        "so_trang": so_trang
    })

    return True


def xem_hang_doi():
    pass


def in_tiep():
    pass

if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
