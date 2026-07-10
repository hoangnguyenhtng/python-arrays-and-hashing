7. Ngày 4: Function, Clean Code, Unpacking
7.1. Mục tiêu ngày 4

Sau ngày 4, bạn cần:

Biết chia chương trình thành hàm nhỏ.
Biết đặt tên hàm rõ nghĩa.
Hiểu *args, **kwargs ở mức sử dụng cơ bản.
Biết unpack tuple/list/dict.
Viết code dễ đọc hơn thay vì gom hết vào một file dài.
7.2. Kiến thức cần học
7.2.1. Function cơ bản
def calculate_bbox_area(bbox):
    x1, y1, x2, y2 = bbox
    return (x2 - x1) * (y2 - y1)

Một hàm tốt nên:

Làm một nhiệm vụ rõ ràng.
Tên hàm nói lên hành động.
Input rõ.
Output rõ.
Không phụ thuộc quá nhiều biến global.
7.2.2. Default parameters
def filter_detections(detections, threshold=0.8):
    return [
        det for det in detections
        if det["confidence"] >= threshold
    ]
7.2.3. Unpacking
point = (100, 200)
x, y = point

bbox = (10, 20, 150, 250)
x1, y1, x2, y2 = bbox

Unpacking với list:

first, *middle, last = [1, 2, 3, 4, 5]

Unpacking dict:

config = {
    "threshold": 0.8,
    "model": "yolo.pt"
}

def run_detection(threshold, model):
    print(threshold, model)

run_detection(**config)
7.2.4. Type hints cơ bản
def bbox_area(bbox: tuple[int, int, int, int]) -> int:
    x1, y1, x2, y2 = bbox
    return (x2 - x1) * (y2 - y1)

Với list:

def count_ok(labels: list[str]) -> int:
    return labels.count("OK")

Lợi ích:

Code dễ đọc hơn.
IDE gợi ý tốt hơn.
Dễ debug hơn.
Người khác đọc code nhanh hiểu hơn.