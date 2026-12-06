# Input: độ C (float)
do_c = float(input("Nhập độ C: "))

# Process: do_f = (do_c * 1.8) + 32
do_f = do_c * 1.8 + 32

# Output: độ F (float)
print(f"Độ F: {do_f}")

# Nếu độ F lớn hơn 80 thì sẽ là "Nóng", ngược lại thì "Không nóng"
if do_f > 80:
    print("Nóng")
else: 
    print("Không nóng")