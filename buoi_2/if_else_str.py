# Làm lại tính năng đăng nhập cơ bản của Facebook

# username_duoc_luu, pass_duoc_luu 

username_duoc_luu = "0949521462"
pass_duoc_luu = "Demo12345*"

username = input("Nhập username (SĐT): ")
password = input("Nhập password: ")

# Nếu username trùng với username được lưu thì "Thành công",
# Nếu username trùng với username được lưu VÀ password KHÔNG trùng với password được lưu thì "Sai password"
# Nếu username KHÔNG trùng với username được lưu VÀ password trùng với password được lưu thì "Sai username"
if username == username_duoc_luu and password == pass_duoc_luu:
    print("Thành công")
elif username == username_duoc_luu and password != pass_duoc_luu:
    print("Thất bại, sai password")
elif username != username_duoc_luu and password == pass_duoc_luu:
    print("Thất bạn, sai username")
else:
    print("Thất bại, không rõ lý do")
