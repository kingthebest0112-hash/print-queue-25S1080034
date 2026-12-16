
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
    """Hiển thị hàng đợi và trả về tổng số trang đang chờ in."""
    # Khởi tạo tổng số trang đang chờ in
    tong_so_trang = 0

    # Duyệt qua hàng đợi theo đúng thứ tự gửi
    for stt, lenh in enumerate(hang_doi, start=1):
        print(
            f"{stt}. Mã SV: {lenh['ma_sv']} - "
            f"Số trang: {lenh['so_trang']}"
        )

        # Cộng số trang của từng lệnh
        tong_so_trang += lenh["so_trang"]

    # Trả về tổng số trang đang chờ
    return tong_so_trang


def in_tiep():
    """In lệnh đầu tiên và trả về tiền in."""
    global giay_con
    # Kiểm tra hàng đợi có lệnh in hay không
    if not hang_doi:
        return -1

    # Lấy lệnh in đầu tiên trong hàng đợi
    lenh = hang_doi[0]

    # Kiểm tra số giấy còn lại có đủ để in không
    if giay_con < lenh["so_trang"]:
        return -1

    # Thực hiện in và xóa lệnh đầu tiên khỏi hàng đợi
    hang_doi.pop(0)

    # Trừ số giấy đã sử dụng
    giay_con -= lenh["so_trang"]

    # Tính và trả về tiền in
    tien_in = lenh["so_trang"] * GIA_TRANG
    return tien_in

if __name__ == "__main__":
    print("Hàng đợi in phòng máy")