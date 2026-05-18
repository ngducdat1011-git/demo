""" 
print(' -- HỆ THỐNG TIEP NHẬN BỆNH NHÂN --- ');
name_patient = input ( 'Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bênh: ');

print(' -- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', symptom);
print('Tuổi:', name_patient);
print ('Triệu chứng:', age);

-- Lỗi đoạn code trên là do sai thứ tự khi in ra thông tin bệnh nhân, khi tên bệnh nhân được in ra lại lấy giá trị của triệu chứng, tuổi lại lấy giá trị của tên bệnh nhân và triệu chứng lại lấy giá trị của tuổi.
"""
# Sửa lỗi đoạn code sau:
print(' -- HỆ THỐNG TIEP NHẬN BỆNH NHÂN --- ');
name_patient = input ( 'Nhập tên bệnh nhân: '); 
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bênh: ');

print(' -- PHIẾU KHÁM BỆNH --- ');
print ('Tên bệnh nhân:', name_patient);
print('Tuổi:', age);
print ('Triệu chứng:', symptom);