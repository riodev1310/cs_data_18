from openpyxl import Workbook, load_workbook


def tao_moi_workbook():
    # Bước 1: Tạo workbook 
    workbook = Workbook()
    # Bước 2: Đi tìm sheet đầu tiên đang hoạt động trong worbook 
    worksheet = workbook.active 
    # Bước 3: Đặt tên cho worksheet 
    worksheet.title = "Products" 
    
    # Tạo các tên cột: Headers 
    headers = ["Mã sản phẩm", "Tên sản phẩm", "Phí sản xuất", "Phí vận chuyển"]

    # Thêm các cột vào trong sheet đang hoạt động 
    worksheet.append(headers)
    
    return workbook, worksheet


def doc_workbook_co_san(file_name): 
    workbook = load_workbook(file_name)
    worksheet = workbook.active
    return workbook, worksheet