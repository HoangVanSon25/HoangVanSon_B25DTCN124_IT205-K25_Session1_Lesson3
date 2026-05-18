# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: 
# Xác định rõ dữ liệu đầu vào: chuỗi ký tự (string) 
# Xác định định dạng đầu ra mong muốn: một chuỗi định dạng chứa thông tin bệnh nhân, mã bệnh án và khoa điều trị.
# Đề xuất giải pháp: ta dùng input để lấy thông tin người dùng và sau đó in ra thông tin đã được định dạng theo yêu cầu.
# Thiết kế thuật toán: 
# 1. Nhập thông tin bệnh nhân: họ và tên, mã bệnh án, khoa điều trị.
# 2. Định dạng và hiển thị thông tin theo mẫu: "Bệnh nhân: {fullName} - Mã BA: {code} - Chuyển tới: {department}".



# (2) Triển khai code
full_name = input("Họ và tên bệnh nhân: ")
code = input("Mã bệnh án")
department = input("Khoa điều trị: ")

print(f"Bệnh nhân: {full_name} - Mã BA: {code} - Chuyển tới: {department}")