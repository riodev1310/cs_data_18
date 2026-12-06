# Kết nối đến Facebook tới khi connection = True => cho vào
saved_username = 'Cybersoft'
current_username = 'Cybersoft'

# 1. Biến điều kiện 
connection = True 
current_connection = False 

# 2. Biểu thức so sánh
while current_connection != connection:
# 3. Code thực thi 
    print("Đang kết nối")
# 4. Phép tính làm thay đổi (1)
    if saved_username == current_username: 
        current_connection = True 

print("Kết nối thành công")