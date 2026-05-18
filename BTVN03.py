""" 
(1) Phân tích và thiết kế giải pháp
Phân tích Input/Output: 
- Input: Họ và tên bệnh nhân (string), Mã bệnh án (string), Khoa/Phòng khám chỉ định (string)
- Output: Phiếu khám bệnh 
Đề xuất giải pháp:
- Sử dụng hàm input() để nhận dữ liệu từ người dùng.
- Sử dụng hàm print() để hiển thị phiếu khám bệnh theo định dạng yêu cầu.
Thiết kế thuật toán:
1. Nhập họ và tên bệnh nhân
2. Nhập mã bệnh án
3. Nhập khoa/phòng khám chỉ định
4. Hiển thị phiếu khám bệnh theo định dạng yêu cầu
"""
# Triển khai code
print('--HỆ THỐNG TIẾP NHẬN BỆNH NHÂN--')
name_patient = input('Nhập họ và tên bệnh nhân: ')
medical_record_code = input('Nhập mã bệnh án: ')
department = input('Nhập khoa/phòng khám chỉ định: ')

print('--PHIẾU KHÁM BỆNH--')
print(f'Bệnh nhân: {name_patient} - Mã BA: {medical_record_code} - Chuyển tới: {department}')

      