PHI_DONG_GOI = 9000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False
    for item in mon:
        if item["ma"] == ma_mon:
            so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
            if so_luong_moi > item["con_lai"]:
                return False
            gio_hang[ma_mon] = so_luong_moi
            return True
    return False


def xem_gio_hang():
    if not gio_hang:
        return 0
    ds_mon = {item["ma"]: item for item in mon}
    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        item = ds_mon[ma_mon]
        thanh_tien = item["gia"] * so_luong
        tong_tien += thanh_tien
        print(f"- {item['ten']} | SL: {so_luong} | Thành tiền: {thanh_tien}")
    return tong_tien

def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1
    ds_mon = {item["ma"]: item for item in mon}
    tong_tien_mon = sum(
        ds_mon[ma_mon]["gia"] * so_luong for ma_mon, so_luong in gio_hang.items()
    )
    tong_phai_tra = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < tong_phai_tra:
        return -1
    for ma_mon, so_luong in gio_hang.items():
        ds_mon[ma_mon]["con_lai"] -= so_luong
    gio_hang.clear()
    return tien_khach_dua - tong_phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")