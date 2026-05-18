""" 
print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TÔN --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = input ("Nhập cân nặng bệnh nhân : ")

print (" --- KIẾM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : ", weight)

# Trường nhóm IT viết thêm dòng này dể kiểm tra dữ liệu của cân nặng
print ("CẢNH BÁO - Kiểu dữ Liệu dang lưu là : ", type(weight))

- Phân tích lỗi:
Hàm input() luôn trả về string, khi nhập vào số thì nó vẫn được lưu dưới dạng chuỗi, dẫn đến việc lưu trữ không chính xác. Nguyên nhân: không ép kiểu dữ liệu sang dạng float
"""
# Sửa lỗi đoạn code sau:
print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TÔN --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = float(input ("Nhập cân nặng bệnh nhân : "))
print (" --- KIẾM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : ", weight)
# Trường nhóm IT viết thêm dòng này dể kiểm tra dữ liệu của cân nặng
print ("CẢNH BÁO - Kiểu dữ Liệu dang lưu là : ", type(weight))
