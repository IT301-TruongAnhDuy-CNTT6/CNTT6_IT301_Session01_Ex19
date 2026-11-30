def find_order(orders, code):
    target_code = code.strip().upper()
    for index, order in enumerate(orders, start=1):
        if order["code"].upper() == target_code:
            return (index, index)
    return (None, len(orders))

def count_status(orders, status):
    target_status = status.strip().lower()
    matched_count = 0
    for order in orders:
        if order["status"].lower() == target_status:
            matched_count += 1
    return matched_count

def orders_of(orders, buyer):
    target_buyer = buyer.strip().lower()
    return [order["code"] for order in orders if order["buyer"].lower() == target_buyer]

def duplicate_codes(orders):
    if len(orders) < 2:
        return []

    sorted_codes = sorted(order["code"] for order in orders)
    duplicates = []
    for index in range(1, len(sorted_codes)):
        current_code = sorted_codes[index]
        if current_code == sorted_codes[index - 1]:
            if not duplicates or duplicates[-1] != current_code:
                duplicates.append(current_code)
    return duplicates

def handle(orders, line):
    parts = line.strip().split()
    if not parts:
        return "Chưa nhập lệnh."

    command = parts[0].upper()

    if command == "TIM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        code = parts[1].upper()
        position, checked = find_order(orders, code)
        if position is None:
            return f"Không tìm thấy {code} (đã xét {checked} đơn)."
        order_status = orders[position - 1]["status"]
        return f"Đơn {code}: {order_status} (vị trí {position}, đã xét {checked} đơn)."

    if command == "DEM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"
        status_text = " ".join(parts[1:])
        matched_count = count_status(orders, status_text)
        return f'Có {matched_count} đơn "{status_text}".'

    if command == "KHACH":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"
        buyer = parts[1].lower()
        codes = orders_of(orders, buyer)
        if not codes:
            return f"Khách {buyer} chưa có đơn."
        return f"Khách {buyer} có {len(codes)} đơn: {', '.join(codes)}."

    if command == "TRUNG":
        dups = duplicate_codes(orders)
        if not dups:
            return "Không có mã đơn trùng."
        return f"Có {len(dups)} mã đơn trùng: {', '.join(dups)}."

    return f"Lệnh không hợp lệ: {command}"

if __name__ == "__main__":
    orders = [
        {"code": "DH1001", "buyer": "an.nguyen", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1003", "buyer": "an.nguyen", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1005", "buyer": "an.nguyen", "status": "Đã hủy"},
    ]
    for line in ["TIM dh1004", "TIM DH9999", "  dem   đang giao ", "KHACH An.Nguyen", "KHACH dung.pham",
                 "TRUNG", "TIM", "XOA DH1001", ""]:
        print(">", line)
        print(handle(orders, line))
