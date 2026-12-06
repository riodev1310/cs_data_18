day_so = [9, 19, 32, 45, 56, 77]

# Cách 1
# for i in range(6):
#     print(day_so[i])
    
# # Cách 2
# for so in day_so: 
#     print(so)
    
# so_chan = 0
loai_so = []
# Cách 3
for i, so in enumerate(day_so): 
    if so % 2 == 0:
        loai_so.insert(i, "Số chẵn")
    else: 
        loai_so.insert(i, "Số lẻ")
        
print(f"Dãy số: {day_so}")
print(f"Loại số: {loai_so}")