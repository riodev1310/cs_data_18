# diem_so = 9

# Khởi tạo danh sách 
# Human:             1  2  3  4
# Python:            0  1  2  3   => Nguyên tắc đếm của Python = Human - 1
danh_sach_diem_so = [9, 8, 0, 8]
print(f"Danh sách ban đầu: {danh_sach_diem_so}")

# Thêm phần tử (thêm số 10 vào cuối)
# danh_sach_diem_so.append(10) # => .append(): giá trị sẽ được tự động thêm vào cuối 
# print(f"Danh sách điểm số sau khi thêm 10 vào cuối: {danh_sach_diem_so}")

# Cách 2: thêm số 10 vào đầu 
danh_sach_diem_so.insert(0, 10)
print(f"Danh sách điểm số sau khi thêm 10 vào đầu: {danh_sach_diem_so}")

# Truy cập vào một phần tử bất kỳ bên trong list 
vi_tri_so_3 = danh_sach_diem_so[2]
print(f"Giá trị tại vị trí số 3 trong danh sách: {vi_tri_so_3}")

# Xoá phần tử 
# danh_sach_diem_so.pop(0)
# print(f"Danh sách sau khi xoá: {danh_sach_diem_so}")

# .pop() xoá phần từ thông qua vị trí 
danh_sach_diem_so.pop(2)
print(f"Danh sách sau khi xoá số 0 thông qua vị trí: {danh_sach_diem_so}")
# .remove() xoá phần từ thông qua chính giá trị của phần tử đó
danh_sach_diem_so.remove(0)
print(f"Danh sách sau khi xoá số 0 thông qua giá trị: {danh_sach_diem_so}")

# Cập nhật phần tử bất kỳ trong danh sách 