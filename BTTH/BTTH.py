# Hệ thống khám bệnh
from random import random
patient_name = input("Nhập tên bệnh nhân: ")
patient_gender = input("Nhập giới tính: ")
patient_birthyear = int(input("Nhập năm sinh: "))
patient_phone = input("Nhập số điện thoại: ")
patient_email = input("Nhập email: ")
patient_symptom = input("Nhập triệu chứng: ")
patient_fee = float(input("Nhập chi phí khám bệnh: "))


# Hệ thống phải tự động sinh mã bệnh nhân theo định dạng: bệnh nhân + Năm sinh + 3 số ngẫu nhiên
random_number = int(random() * 1000)
print("--THẺ BỆNH NHÂN--")
print(f"Mã bệnh nhân: BN{patient_birthyear}{random_number}")
print(f"Tên bệnh nhân: {patient_name}")
print(f"Giới tính bệnh nhân: {patient_gender}")
print(f"Năm sinh: {patient_birthyear}")
print(f"Điện thoại: {patient_phone}")
print(f"Email: {patient_email}")
print(f"Triệu chứng: {patient_symptom}")
print(f"Chi phí: {patient_fee}")