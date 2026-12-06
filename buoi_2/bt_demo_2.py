kwh = int(input("Nhập số Kwh: "))
so_tien = 0

if kwh > 200:
    so_kwh_can_tinh = kwh - 200 
    so_tien += so_kwh_can_tinh * 3_000 
    kwh -= so_kwh_can_tinh
if 101 <= kwh <= 200:
    so_kwh_can_tinh = kwh - 100 
    so_tien += so_kwh_can_tinh * 2_500 
    kwh -= so_kwh_can_tinh
if 51 <= kwh <= 100:
    so_kwh_can_tinh = kwh - 50
    so_tien += so_kwh_can_tinh * 2_000  
    kwh -= so_kwh_can_tinh
if 50 >= kwh >= 0: 
    so_tien += kwh * 1_800

mess = f"Số tiền điện phải trả: {so_tien}"
print(mess)


# 320 => (50 + 50 + 100 + 120)
# 50 kw đầu => kw * 1,8
# 50 tiếp theo => kw * 2
# 100 tiếp theo => kw * 2,5
# 120 tiếp theo => kw * 3 