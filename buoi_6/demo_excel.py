# Cho người dùng nhập vào mã sản phẩm, tên sản phẩm, phí sản xuất, phí vận chuyển 
# => Lưu tất cả vào file Excel
from ham import doc_workbook_co_san, tao_moi_workbook
import os 



# Kiểm tra xem file tồn tại trong folder chưa 
if os.path.exists("production_information.xlsx"):
    workbook, worksheet = doc_workbook_co_san("production_information.xlsx")
else: 
    workbook, worksheet = tao_moi_workbook() 


# Nhập 
product_id = input("Nhập mã sản phẩm: ")
product_name = input("Nhập tên sản phẩm: ")
production_cost = float(input("Nhập phí sản xuất: "))
shipping_cost = float(input("Nhập phí vận chuyển: ")) 

# Lưu thành một hàng data, lưu trong file Excel 
data = [product_id, product_name, production_cost, shipping_cost]

# Lưu vào file Excel 
worksheet.append(data)

# Lưu file Excel 
workbook.save("production_information.xlsx")