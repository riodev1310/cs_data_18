# Tên hàm: tong_tien_dien 
# Tham số: kwh
# Thuật toán: tính theo nguyên tắc luỹ tiến
# Kết quả trả về: tổng tiền điện 

def tong_tien_dien(kwh):
    so_tien = 0
    if kwh > 200:
        kwh, tien = cach_tinh_tien(kwh, 200, 3_000)
        so_tien += tien
    if 101 <= kwh <= 200:
        kwh, tien = cach_tinh_tien(kwh, 100, 2_500)
        so_tien += tien  
    if 51 <= kwh <= 100:
        kwh, tien = cach_tinh_tien(kwh, 50, 2_000)
        so_tien += tien
    if 50 >= kwh >= 0: 
        so_tien += kwh * 1_800
    
    return so_tien 


# Tên hàm: cach_tinh_ten
# Tham số: kwh, so_dien_theo_bac, don_gia
# Thuật toán: tính so_kwh_can_tinh, cộng dồn vào so_tien
# Kết quả trả về: kwh sau khi tính xong còn bao nhiêu, số tiền trong số kwh đó
def cach_tinh_tien(kwh, so_dien_theo_bac, don_gia):
    so_kwh_can_tinh = kwh - so_dien_theo_bac
    tien = so_kwh_can_tinh * don_gia
    kwh -= so_kwh_can_tinh 
    
    return kwh, tien