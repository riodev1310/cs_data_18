# Code một hàm remove một phần tử bất kỳ trong list, và trả về list mới 

# Tên hàm (input): remove_and_return_list
# Tham số (input): số sẽ bị remove, danh sách cần được remove
# Hàm xử lý gì (process): thực hiện remove phần tử trong list, trả về list mới sau khi đã remove phần tử
# Có trả về kết quả gì không? (output): list mới
 # không đụng đến danh_sach gốc, để lỡ có chuyện gì, còn xem lại 
 
# def remove_and_return_list(danh_sach, num):
#     # Kiểm tra xem num còn trong danh_sach 
#     # Còn => .remove() 
#     # KHÔNG còn => trả về list mới
#     print("Hàm này bị trùng")

def remove_and_return_list(danh_sach, num):
    # Kiểm tra xem num còn trong danh_sach 
    # Còn => .remove() 
    # KHÔNG còn => trả về list mới
    danh_sach_moi = danh_sach.copy()
    
    while num in danh_sach_moi:
        danh_sach_moi.remove(num)

    return danh_sach_moi



# Tên hàm: tong_2_so
# Tham số: so_1, so_2
# Thuật toán: cộng so_1 với so_2
# Có trả về không? Có => tổng 2 số 
def tong_2_so(so_1, so_2):
    tong = so_1 + so_2 
    return tong 


def tong_day_so(day_so): 
    tong = 0
    for so in day_so:
        tong += so 
    return tong 