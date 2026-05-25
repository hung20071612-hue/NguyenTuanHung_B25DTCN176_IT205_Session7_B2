transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

transaction.strip()

parts = transaction.split("|") # sai do các thành phần cách nhau bằng kí hiệu | chứ không phải kí hiệu này -

student_name = parts[0].lower().title().strip()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].upper().strip()

print( "Học viên: ", student_name)
print( "Khóa học: ", course_code)
print(f"Số tiên: {amount:,} VND")
print("Trạng thái: ", status)