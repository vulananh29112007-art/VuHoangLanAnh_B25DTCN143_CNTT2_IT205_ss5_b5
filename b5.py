# Input:
# - menu_choice (int): lựa chọn menu
# - number_branch (int): số lượng chi nhánh
# - number_class (int): số lớp học của từng chi nhánh
# - student_count (int): số học viên của từng lớp
#
# Output:
# - Tổng số học viên từng chi nhánh
# - Chi nhánh có nhiều học viên nhất
# - Danh sách lớp dưới 10 học viên
# - Thông báo lỗi nếu nhập sai

# bc làm
# 1. Hiển thị menu bằng while True
# 2. Người dùng chọn chức năng
# 3. Nếu chọn 1 → nhập dữ liệu chi nhánh và lớp
# 4. Kiểm tra dữ liệu hợp lệ
# 5. Thống kê và in kết quả
# 6. Nếu chọn 2 → hiển thị hướng dẫn
# 7. Nếu chọn 3 → thoát chương trình

while True:

    print("""
===== HỆ THỐNG THỐNG KÊ HỌC VIÊN =====

1. Nhập dữ liệu và xem báo cáo
2. Hướng dẫn sử dụng
3. Thoát chương trình
""")

    menu_choice = int(input("Nhập lựa chọn: "))

    if menu_choice == 1:

        number_branch = int(input("Nhập số lượng chi nhánh: "))

        max_students = 0
        top_branch = 0

        for i in range(number_branch):

            print(f"\n--- Chi nhánh {i + 1} ---")

            number_class = int(input("Nhập số lượng lớp học: "))

            total_students = 0
            low_student_class = False

            for j in range(number_class):

                while True:

                    student_count = int(input(f"Nhập số học viên lớp {j + 1}: "))

                    if student_count < 0:
                        print("Số học viên không được âm. Vui lòng nhập lại.")
                        continue

                    break

                total_students += student_count

                if student_count < 10:
                    low_student_class = True
                    print(f"Lớp {j + 1} có sĩ số thấp ({student_count} học viên)")

            print(f"Tổng số học viên chi nhánh {i + 1}: {total_students}")

            if low_student_class == False:
                print("Không có lớp nào dưới 10 học viên")

            if total_students > max_students:
                max_students = total_students
                top_branch = i + 1

        print(f"\nChi nhánh có nhiều học viên nhất: Chi nhánh {top_branch} ({max_students} học viên)")

    elif menu_choice == 2:

        print("""
===== HƯỚNG DẪN SỬ DỤNG =====

- Chọn chức năng từ menu
- Nhập số lượng chi nhánh
- Nhập số lớp của từng chi nhánh
- Nhập số học viên từng lớp
- Hệ thống sẽ tự động thống kê
""")

    elif menu_choice == 3:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")