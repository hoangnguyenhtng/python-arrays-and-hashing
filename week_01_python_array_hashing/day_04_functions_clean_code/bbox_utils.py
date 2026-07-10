def bbox_area(bbox):
    x1, y1, x2, y2 = bbox
    return (x2 - x1) * (y2 - y1)

def bbox_center(bbox):
    x1, y1, x2, y2 = bbox
    x_center = (x1 + x2) / 2
    y_center = (y1 + y2) / 2
    return (x_center, y_center)

def is_valid_bbox(bbox):
    x1, y1, x2, y2 = bbox
    return x1 < x2 and y1 < y2

def scale_bbox(bbox, scale):
    x1, y1, x2, y2 = bbox
    width = x2 - x1
    height = y2 - y1
    new_width = width * scale
    new_height = height * scale
    new_x1 = x1 - (new_width - width) / 2
    new_y1 = y1 - (new_height - height) / 2
    new_x2 = x2 + (new_width - width) / 2
    new_y2 = y2 + (new_height - height) / 2
    return (new_x1, new_y1, new_x2, new_y2)

def filter_by_confidence(detections, threshold=0.8):
    return [det for det in detections if det['confidence'] >= threshold]

def group_detections_by_class(detections):
    # { "phone": [ {"bbox": ..., "class": "phone", "confidence": 0.95}, {"bbox": ..., "class": "phone", "confidence": 0.88} ], "label": [ {"bbox": ..., "class": "label", "confidence": 0.72} ] }
    grouped = {}
    for det in detections:
        cls = det['class']
        if cls not in grouped:
            grouped[cls] = []
        grouped[cls].append(det)
    return grouped

