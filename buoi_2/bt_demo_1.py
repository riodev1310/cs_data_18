'''
Input: Điểm => float
Output: Xếp loại học lực => string
Quy trình: 
- Trường hợp
    + 10 <= Điểm <= 0:
        => Đúng => Tiếp tục so sánh để phân loại
        => Sai => Kết thúc chương trình, yêu cầu nhập lại

    + Điểm >= 9.0 
        => Đúng => "Xuất sắc"
        => Sai => Tiếp tục so sánh 

    + 8.0 <= Điểm < 9.0
        => Đúng => "Giỏi"
        => Sai => Tiếp tục so sánh 

    + 6.5 <= Điểm < 8.0
        => Đúng => "Khá"
        => Sai => Tiếp tục so sánh
    
    + 5.0 <= Điểm < 6.5
        => Đúng => "Trung bình"
        => Sai => Tiếp tục so sánh

    + Điểm <= 5.0 => "Yếu"
'''

diem = float(input("Nhập điểm số: "))
xep_loai = ""

if 9.0 <= diem <= 10:
    xep_loai = "Xuất sắc"
elif 8.0 <= diem < 9.0: 
    xep_loai = "Giỏi"
elif 6.5 <= diem < 8.0: 
    xep_loai = "Khá"
elif 5.0 <= diem < 6.5: 
    xep_loai = "Trung bình"
elif 0 <= diem < 5.0: 
    xep_loai = "Yếu"
else: 
    xep_loai = "Không xác định"
    
mess = f"Sinh viên này đạt kết quả là {xep_loai}"
print(mess)