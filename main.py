"""
Phần 1: PHÂN TÍCH LỖI VÀ THIẾT KẾ GIẢI PHÁP:
1. Tại sao append() làm thay đổi yesterday_prescription? Bản chất phép gán "="?
-> Phép gán new_prescription = old_prescription KHÔNG tạo ra một danh sách mới. Nó chỉ tạo ra một cái tên mới trỏ về cùng một địa chỉ bộ nhớ chứa List gốc. Đây gọi là hiện tượng tham chiếu. Do đó, sửa biến mới cũng là sửa biến cũ.
2. Cách tạo bản sao (copy) độc lập của List?
-> Có thể dùng ít nhất 2 cách phổ biến sau:
- Cách 1: Dùng phương thức copy() -> new_list = old_list.copy()
- Cách 2: Dùng cú pháp cắt (slicing) -> new_list = old_list[:]
- (Mở rộng: Dùng list() -> new_list = list(old_list))
3. Tại sao lệnh replace() không có tác dụng?
-> Vì String là kiểu dữ liệu bất biến. Hàm replace() tính toán và sinh ra một chuỗi mới hoàn toàn chứ không tự động thay đổi giá trị đang nằm bên trong List.
4. Cần sửa lại cú pháp gán như thế nào?
-> Phải cập nhật lại chuỗi mới vào đúng vị trí index 0 của List:
new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
"""

# Phần 2.code
def update_prescription(old_prescription: list) -> list:
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription

def main():
    yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]
    today_prescription = update_prescription(yesterday_prescription)
    print("Đơn thuốc hôm qua:", yesterday_prescription)
    print("Đơn thuốc hôm nay:", today_prescription)
main()