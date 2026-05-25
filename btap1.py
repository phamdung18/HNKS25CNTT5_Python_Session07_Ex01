#Trong Python, chuỗi string có tính bất biến nghĩa là sau khi tạo ra chuỗi ta không thể thay đổi trực tiếp nội dung của nó
#student_name.title() cũng chỉ trả về một chuỗi mới có định dạng viết hoa chữ cái đầu mỗi từ.
#student_code.upper() trả về chuỗi mới viết hoa toàn bộ ký tự, do không gán lại nên student_code vẫn giữ nguyên
#email.lower() chỉ tạo ra chuỗi mới viết thường toàn bộ, biến email ban đầu không bị thay đổi vì kết quả không được lưu lại
#Muốn các phương thức xử lý chuỗi có hiệu lực, cần gán kết quả trả về của các phương thức cho biến.

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)