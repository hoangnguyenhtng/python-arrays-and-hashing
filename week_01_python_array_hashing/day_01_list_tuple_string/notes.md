4. Ngày 1: List, Tuple, String, Slicing
4.1. Mục tiêu ngày 1

Sau ngày 1, bạn cần:

Hiểu rõ list, tuple, str.
Biết khi nào dùng list, khi nào dùng tuple.
Thành thạo indexing, slicing, negative index.
Biết thêm, sửa, xóa, sắp xếp phần tử trong list.
Biết xử lý chuỗi cơ bản phục vụ OCR, barcode, tên file ảnh.
4.2. Kiến thức cần học
4.2.1. List

list là kiểu dữ liệu dạng danh sách, có thể thay đổi được.

Ví dụ:

numbers = [1, 2, 3, 4, 5]
names = ["T1", "T2", "ROI", "Camera1"]
mixed = [1, "OK", 3.14, True]

Các thao tác cần nắm:

items = [10, 20, 30]

items.append(40)
items.insert(1, 15)
items.remove(20)
last_item = items.pop()

items[0] = 99
length = len(items)

Cần hiểu:

append() thêm vào cuối.
insert() thêm vào vị trí bất kỳ.
remove() xóa theo giá trị.
pop() xóa theo index và trả về phần tử bị xóa.
len() lấy số lượng phần tử.
4.2.2. Indexing và slicing
arr = [10, 20, 30, 40, 50]

print(arr[0])      # 10
print(arr[-1])     # 50
print(arr[1:4])    # [20, 30, 40]
print(arr[:3])     # [10, 20, 30]
print(arr[2:])     # [30, 40, 50]
print(arr[::-1])   # đảo ngược list

Cần đặc biệt hiểu arr[start:end:step].

Ví dụ:

arr = [0, 1, 2, 3, 4, 5, 6]

print(arr[::2])    # [0, 2, 4, 6]
print(arr[1::2])   # [1, 3, 5]
print(arr[::-1])   # [6, 5, 4, 3, 2, 1, 0]

Ứng dụng trong Computer Vision:

Cắt danh sách ảnh.
Lấy batch ảnh.
Đảo thứ tự frame.
Lấy mỗi N frame trong video.
4.2.3. Tuple

tuple giống list nhưng không thay đổi được.

point = (100, 200)
bbox = (10, 20, 150, 250)

Ứng dụng:

x, y = point
x1, y1, x2, y2 = bbox

Trong Computer Vision, tuple thường dùng cho:

Tọa độ điểm: (x, y)
Bounding box: (x1, y1, x2, y2)
Kích thước ảnh: (width, height)
Màu BGR/RGB: (255, 0, 0)
4.2.4. String

Chuỗi rất quan trọng khi xử lý tên file, barcode, OCR, IMEI.

text = "IMEI: 356789123456789"

print(text.lower())
print(text.upper())
print(text.strip())
print(text.replace("IMEI:", ""))
print(text.split(":"))

Các hàm cần nắm:

Hàm	Ý nghĩa
strip()	Xóa khoảng trắng đầu/cuối
split()	Tách chuỗi
join()	Ghép chuỗi
replace()	Thay thế
startswith()	Kiểm tra bắt đầu
endswith()	Kiểm tra kết thúc
isdigit()	Kiểm tra toàn số
lower()	Chuyển chữ thường
upper()	Chuyển chữ hoa

Ví dụ xử lý IMEI:

raw = " IMEI: 356789123456789 "
imei = raw.strip().replace("IMEI:", "").strip()

if imei.isdigit() and len(imei) == 15:
    print("Valid IMEI")
else:
    print("Invalid IMEI")