employees = [
    {"name": "Alice", "department": "HR", "salary": 700},
    {"name": "Bob", "department": "IT", "salary": 1200},
    {"name": "Charlie", "department": "IT", "salary": 1100},
    {"name": "Diana", "department": "HR", "salary": 800},
    {"name": "Eve", "department": "Finance", "salary": 950},
    {"name": "Frank", "department": "Finance", "salary": 1050} 
]

# 1 Tính tổng lương theo phòng ban 
salary_by_dept = {} # tên phòng ban: tổng lương của phòng ban đó 

for emp in employees: 
    department = emp["department"] 
    salary = emp["salary"]
    
    # Kiểm tra department đã tồn tại trong salary_by_dept chưa 
    # Nếu rồi thì cập nhật => += 
    # Nếu chưa thì thêm mới => = 
    if department not in salary_by_dept: 
        salary_by_dept[department] = salary 
    else:
        salary_by_dept[department] += salary 
        
print(salary_by_dept)