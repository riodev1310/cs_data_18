# Object Oriented Programming 
# Class (Lớp đối tượng) => Instance (thực thể của đối tượng)

# Class: Employee => Instance: Nguyễn Việt An


class Employee: # name, department, salary, active 

# Thuộc tính: thông tin của class (name, department, salary, active)
    # Hàm khởi tạo: khởi tạo thông tin cho class 
    def __init__(self, name, department, salary, active):
        self.name = name 
        self.department = department 
        self.salary = salary
        self.active = active
        

class Manager: 
    def __init__(self, name, department, salary, active, employee_list): 
        self.name = name 
        self.department = department 
        self.salary = salary 
        self.active = active 
        self.employee_list = employee_list 
    
    def tong_luong_theo_phong(self):
        salary_by_dept = {}
        
        for emp in self.employee_list: 
            department = emp.department
            salary = emp.salary
            
            # Kiểm tra department đã tồn tại trong salary_by_dept chưa 
            # Nếu rồi thì cập nhật => += 
            # Nếu chưa thì thêm mới => = 
            if department not in salary_by_dept: 
                salary_by_dept[department] = salary 
            else:
                salary_by_dept[department] += salary 
                
        return salary_by_dept
    
    
    def so_nhan_vien(self): 
        count_by_dept = {}
        
        for emp in self.employee_list: 
            dept = emp.department 
            count_by_dept[dept] = count_by_dept.get(dept, 0) + 1 
        
        return count_by_dept