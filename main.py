# PHÂN TÍCH THIẾT KẾ GIẢI PHÁP

# 1. Input
# Dữ liệu nhân sự được lưu trong một chuỗi raw_data.
# Mỗi nhân viên được phân tách bằng dấu "|".
# Các trường thông tin được phân tách bằng dấu ";".
#
# Ví dụ:
# EMP-001; nguyen van a ;0987654321;sale

# 2. Output
# Menu gồm 4 chức năng:
# 1. Hiển thị dữ liệu gốc
# 2. Chuẩn hóa dữ liệu và in báo cáo
# 3. Tìm kiếm nhân viên theo mã ID
# 4. Thoát chương trình

# 3. Thuật toán

# Chức năng 1:
# - In trực tiếp biến raw_data.

# Chức năng 2:
# - Tách danh sách nhân viên bằng split("|").
# - Tách từng trường bằng split(";").
# - Chuẩn hóa:
#     + ID: strip().upper()
#     + Họ tên: strip().title()
#     + Phòng ban: strip().upper()
#     + Số điện thoại:
#         * Xóa dấu "-" bằng replace("-", "")
#         * Nếu chỉ chứa số -> che 5 số cuối.
#         * Nếu chứa ký tự khác số -> "Invalid Format"
# - In báo cáo bằng f-string.

# Chức năng 3:
# - Nhập mã nhân viên.
# - Xóa khoảng trắng bằng strip().
# - Chuyển thành chữ hoa bằng upper().
# - So sánh với ID đã chuẩn hóa.
# - Nếu tìm thấy -> hiển thị thông tin.
# - Nếu không tìm thấy -> "Không tìm thấy nhân viên".

# Chức năng 4:
# - Hiển thị "Thoát chương trình".
# - Kết thúc vòng lặp.

# 4. Edge Cases

# Edge Case 1:
# 0912-345-678
# -> 0912345678
# -> 091234*****

# Edge Case 2:
# 0988abc123
# -> Invalid Format

# Edge Case 3:
# Người dùng nhập:
# " emp-002 "
# -> EMP-002
# Vẫn tìm thấy dữ liệu.

# Edge Case 4:
# Người dùng nhập menu ngoài phạm vi 1-4
# hoặc nhập chữ.
# -> "Lựa chọn không hợp lệ, vui lòng nhập lại!"

raw_data = (
    " EMP-001; nguyen van a ;0987654321;sale | "
    "Emp-002; Tran Thi b; 0912-345-678 ; mkt | "
    "EMP-003 ; le van c ; 0988abc123 ; IT "
)


def format_phone(phone):
    phone = phone.strip().replace("-", "")

    if not phone.isdigit():
        return "Invalid Format"

    return phone[:6] + "*****"


def get_employee_data():
    employee_list = []

    employees = raw_data.split("|")

    for employee in employees:
        fields = employee.split(";")

        if len(fields) != 4:
            continue

        emp_id = fields[0].strip().upper()
        name = fields[1].strip().title()
        phone = format_phone(fields[2])
        department = fields[3].strip().upper()

        employee_list.append({
            "id": emp_id,
            "name": name,
            "phone": phone,
            "department": department
        })

    return employee_list

def show_raw_data():
    print("\n===== DỮ LIỆU GỐC =====")
    print(raw_data)

def show_report():
    print("\n===== BÁO CÁO NHÂN SỰ =====")

    employee_list = get_employee_data()

    print(f"{'ID':<10} {'HỌ TÊN':<20} {'SĐT':<15} {'PHÒNG BAN'}")
    print("-" * 60)

    for employee in employee_list:
        print(
            f"{employee['id']:<10} "
            f"{employee['name']:<20} "
            f"{employee['phone']:<15} "
            f"{employee['department']}"
        )

def search_employee():
    search_id = input("\nNhập mã nhân viên: ").strip().upper()

    employee_list = get_employee_data()

    for employee in employee_list:
        if employee["id"] == search_id:
            print("\n===== THÔNG TIN NHÂN VIÊN =====")
            print(f"ID: {employee['id']}")
            print(f"Họ tên: {employee['name']}")
            print(f"SĐT: {employee['phone']}")
            print(f"Phòng ban: {employee['department']}")
            return

    print("Không tìm thấy nhân viên")

def show_menu():
    print("\n----- HỆ THỐNG QUẢN LÝ NHÂN SỰ -----")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

while True:
    show_menu()

    choice = input("Chọn chức năng (1-4): ").strip()

    if choice == "1":
        show_raw_data()

    elif choice == "2":
        show_report()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")