danh_sach_diem_so = [9, 8, 0, 8]

# print(f"Danh sách ban đầu: {danh_sach_diem_so}")

# Xoá toàn bộ số 8
danh_sach_diem_so.remove(8) # => [9, 0, 8]
danh_sach_new = danh_sach_diem_so.copy() # => [9, 0, 8]
print(f"Danh sách sau khi xoá 8 lần 1: {danh_sach_new}")

danh_sach_new.remove(0) # => danh_sach_new = [9, 8]
# => danh_sach_diem_so => [9, 0, 8]
print(f"Danh sách ban đầu: {danh_sach_diem_so}")
print(f"Danh sách new: {danh_sach_new}")

# danh_sach_diem_so.remove(8)
# print(f"Danh sách sau khi xoá 8 lần 3: {danh_sach_diem_so}")


# Truy cập phần tử tại vị trí bất kỳ 

danh_sach_diem_so = [9, 8, 0, 8]

# Cập nhật
danh_sach_diem_so[1] = 7 
print(f"Danh sách sau khi cập nhật vị trí số 1 thành 7: {danh_sach_diem_so}")