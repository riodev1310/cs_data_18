# name, department, salary, active 

# emp = ["Nguyễn Việt An", "AI", 1000, True] # Sai 

emp = {
    "name": "Nguyễn Việt An", 
    "department": "AI", 
    "salary": 1000, 
    "active": True 
}

emp["salary"] = 1200
emp["role"] = "AI Engineer"

for key, value in emp.items(): 
    if value == "AI Engineer":
        print(key)
# print(emp)