6. Ngày 3: Comprehension và xử lý dữ liệu gọn
6.1. Mục tiêu ngày 3

Sau ngày 3, bạn cần:

Thành thạo list comprehension.
Biết dùng dict comprehension.
Biết dùng set comprehension.
Biết viết code ngắn nhưng vẫn dễ đọc.
Biết thay thế vòng lặp đơn giản bằng comprehension.
6.2. Kiến thức cần học
6.2.1. List comprehension

Cú pháp:

new_list = [expression for item in iterable]

Ví dụ:

numbers = [1, 2, 3, 4]
squares = [x * x for x in numbers]

Có điều kiện:

even_numbers = [x for x in numbers if x % 2 == 0]

Ví dụ CV:

image_files = ["a.png", "b.txt", "c.jpg", "d.bmp"]

valid_images = [
    file for file in image_files
    if file.lower().endswith((".png", ".jpg", ".bmp"))
]
6.2.2. Dict comprehension
names = ["cam1", "cam2", "cam3"]

camera_status = {name: "OFFLINE" for name in names}

Ví dụ:

scores = {"img1": 0.95, "img2": 0.45, "img3": 0.88}

result = {
    image: "OK" if score >= 0.8 else "NG"
    for image, score in scores.items()
}
6.2.3. Set comprehension
files = ["a.png", "b.jpg", "c.png"]

extensions = {file.split(".")[-1] for file in files}
print(extensions)
6.2.4. Nested comprehension
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flatten = [value for row in matrix for value in row]

Ứng dụng:

Flatten danh sách detection.
Flatten danh sách ảnh từ nhiều camera.
Chuyển dữ liệu nhiều lớp thành dạng phẳng để thống kê.