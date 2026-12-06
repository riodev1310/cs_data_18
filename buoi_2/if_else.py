doanh_thu = 10
chi_phi = 70

# Cấu trúc rẽ nhánh: if-else 

# IF(doanh_thu > chi_phi; 'Lời'; 'Lỗ') => Excel

# => Nếu doanh thu > chi phí => kết quả sẽ là 'Lời', ngược lại thì sẽ là 'Lỗ'
print("Chạy trong mọi trường hợp")

if doanh_thu > chi_phi: # Code cha
    print("Lời") # Code con (Block)
else:
    print("Lỗ")