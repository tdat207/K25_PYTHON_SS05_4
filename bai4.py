"""
Phân tích:
- Đầu vào: Nhập số chi nhánh, số học viên (kiểu int).
- Đầu ra: In trạng thái của từng lớp học.

Cách làm:
- Vòng lặp ngoài duyệt chi nhánh. Vòng lặp trong chạy 2 lần vì mặc định có 2 lớp.
- Chặn lỗi nhập số âm: Dùng while True bọc quanh chỗ nhập. Nếu nhập bé hơn 0 thì báo lỗi bắt nhập lại. Nhập đúng từ 0 trở lên thì break thoát while.
- Đánh giá trạng thái: Dùng if elif else. Bằng 0 thì vắng toàn bộ bỏ qua luôn. Bé hơn 20 thì nhắc nhở. Còn lại thì ổn định.
"""

# Code
branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")
    
    for class_num in range(1, 3):
        
        # Chốt chặn bắt nhập lại nếu sai
        while True:
            students = int(input(f"Nhập số học viên đi học của lớp {class_num}: "))
            
            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break 
                
        # Xét trạng thái sau khi đã nhập đúng
        if students == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        elif students < 20:
            print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp cần được nhắc nhở theo dõi")
        else:
            print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp học ổn định")

branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"Chi nhánh {branch}:")
    
    for class_num in range(1, 3):
        while True:
            students = int(input(f"Nhập số học viên đi học của lớp {class_num}: "))
            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break
        if students == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        elif students < 20:
            print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp cần được nhắc nhở theo dõi")
        else:
            print(f"Chi nhánh {branch} - Lớp {class_num}: Lớp học ổn định")