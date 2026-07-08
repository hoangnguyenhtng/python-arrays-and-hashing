5. Ngày 2: Dictionary, Set, Counter, defaultdict
5.1. Mục tiêu ngày 2

Sau ngày 2, bạn cần:

Thành thạo dict và set.
Biết dùng dict để ánh xạ dữ liệu.
Biết dùng set để kiểm tra trùng lặp nhanh.
Biết dùng Counter để đếm.
Biết dùng defaultdict để nhóm dữ liệu.
5.2. Kiến thức cần học
5.2.1. Dictionary

dict lưu dữ liệu theo dạng key-value.

camera_config = {
    "camera_id": 0,
    "exposure": 12000,
    "gain": 1.5,
    "width": 1920,
    "height": 1080
}

Truy cập:

print(camera_config["exposure"])
print(camera_config.get("fps", 30))

Thêm/sửa:

camera_config["fps"] = 60
camera_config["exposure"] = 15000

Duyệt dict:

for key, value in camera_config.items():
    print(key, value)
5.2.2. Set

set lưu các giá trị không trùng lặp.

labels = {"OK", "NG", "OK", "UNKNOWN"}
print(labels)
# {'OK', 'NG', 'UNKNOWN'}

Kiểm tra nhanh:

valid_labels = {"OK", "NG"}

if "OK" in valid_labels:
    print("Valid")

Ứng dụng:

Kiểm tra ảnh trùng tên.
Kiểm tra label hợp lệ.
Kiểm tra class detection có nằm trong danh sách cho phép không.
5.2.3. Counter
from collections import Counter

labels = ["OK", "NG", "OK", "OK", "NG"]
counter = Counter(labels)

print(counter)
print(counter["OK"])
print(counter.most_common(1))

Ứng dụng:

Đếm số ảnh OK/NG.
Đếm số barcode hợp lệ/không hợp lệ.
Đếm số class xuất hiện trong detection.
5.2.4. defaultdict
from collections import defaultdict

groups = defaultdict(list)

groups["OK"].append("img_001.png")
groups["NG"].append("img_002.png")
groups["OK"].append("img_003.png")

print(groups)

Ứng dụng:

Nhóm ảnh theo label.
Nhóm ảnh theo ngày.
Nhóm detection theo class.
Nhóm file theo extension.