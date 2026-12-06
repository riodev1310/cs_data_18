danh_sach_hoc_sinh = ["An", "Ánh", "Ân", "Bình", "Cường", "Chi"]

# lấy ra các học sinh tên bắt đầu bằng chữ A 
danh_sach_hoc_sinh_A = []

for ten in danh_sach_hoc_sinh: 
    if ten[0] in ["A", "Á", "À", "Ả", "Â", "Ã"]: 
        danh_sach_hoc_sinh_A.append(ten)

print(f"Danh sách học sinh có tên bắt đầu bằng chữ A: {danh_sach_hoc_sinh_A}")
# message = "Ánh"
# for chu_cai in message: 
#     print(chu_cai)