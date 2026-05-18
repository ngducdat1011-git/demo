""" 
Hệ thống cần cung cấp giao diện dòng lệnh để điều dưỡng nhập:
Mã bệnh nhân (Ví dụ: BN999)
Nhiệt độ cơ thể (Bắt buộc phải lưu là số thực - Float. Ví dụ: 37.5)
Nhịp tim (Bắt buộc phải lưu là số nguyên - Integer. Ví dụ: 85)
Sau khi nhập, hệ thống phải in ra thông tin bệnh nhân kèm theo xác nhận kiểu dữ liệu của nhiệt độ và nhịp tim để kiểm tra dữ liệu đã được chuẩn hóa đúng chưa.

--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU
Mã bệnh nhân: BN999
Nhiệt dộ cơ thể: 37.5 độ C

-

Kiểu dữ liệu hệ thống ghi nhận: <class 'float'>
Nhịp tim: 85 nhịp/phút
Kiểu dữ liệu hệ thống ghi nhận: <class 'int'>

Thông báo: Dữ Liệu hợp lệ. Màn hình Monitor dã sẵn sàng kết noi!

Với vai trò kỹ sư phần mềm bảo trì hệ thống, hãy thực hiện:

(1) Phân tích lỗi
Dò luồng thực thi của chương trình (trace code)
Giải thích đặc điểm của hàm input() trong Python
Chỉ ra nguyên nhân tại sao dữ liệu nhập là số nhưng lại được lưu dưới dạng chuỗi
(2) Sửa lỗi
Viết lại mã nguồn đúng chuẩn, áp dụng ép kiểu dữ liệu (Type Casting)
Đảm bảo sau khi sửa, lệnh kiểm tra print(type(cân_nặng)) phải trả về <class 'float'>


"""