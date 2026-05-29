# code ban đầu

# student_name = "  nguYEn vAn a  "
# student_code = "  rk-001-python  "
# email = "  Student01@GMAIL.COM  "

# student_name.strip()
# student_name.title()

# student_code.strip()
# student_code.upper()

# email.strip()
# email.lower()

# print("Họ tên:", student_name)
# print("Mã học viên:", student_code)
# print("Email:", email)


'''
Phân tích lỗi

1. Vì sao student_name.strip() không làm thay đổi trực tiếp student_name?

Vì chuỗi trong Python là immutable (bất biến).
strip() trả về chuỗi mới, không sửa chuỗi gốc.

2. Vì sao student_name.title() không tạo ra "Nguyen Van A"?

Vì title() được gọi nhưng kết quả không được gán lại cho student_name.

3. Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?

Vì upper() chỉ trả về chuỗi mới,
không thay đổi trực tiếp biến student_code.

4. Vì sao email.lower() không làm email chuyển thành chữ thường?

Vì lower() cũng trả về chuỗi mới
nhưng chương trình không lưu kết quả lại.

'''


# Sửa lỗi

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)