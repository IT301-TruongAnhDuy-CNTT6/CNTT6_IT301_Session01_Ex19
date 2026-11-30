import platform
import sys
import timeit
from collections import Counter
from cskh import duplicate_codes

def duplicate_codes_counter_raw(orders):
    counts = Counter(order["code"] for order in orders)
    return [code for code, total in counts.items() if total >= 2]

def duplicate_codes_counter_sorted(orders):
    counts = Counter(order["code"] for order in orders)
    return sorted(code for code, total in counts.items() if total >= 2)

if __name__ == "__main__":
    orders_200k = [
        {"code": f"DH{i % 150000:06d}", "buyer": "k", "status": "Đã giao"}
        for i in range(200000)
    ]

    sort_time = timeit.timeit(lambda: duplicate_codes(orders_200k), number=5) / 5
    counter_raw_time = timeit.timeit(lambda: duplicate_codes_counter_raw(orders_200k), number=5) / 5
    counter_sorted_time = timeit.timeit(lambda: duplicate_codes_counter_sorted(orders_200k), number=5) / 5

    sample = [{"code": "DH3"}, {"code": "DH1"}, {"code": "DH3"}, {"code": "DH2"}, {"code": "DH1"}]
    print("Python:", sys.version.split()[0], "| OS:", platform.system(), platform.release(), "| CPU:", platform.processor())
    print(f"Sắp xếp bản sao (200.000 đơn): {sort_time:.6f} giây")
    print(f"Counter chưa sắp xếp (200.000 đơn): {counter_raw_time:.6f} giây")
    print(f"Counter có sắp xếp (200.000 đơn): {counter_sorted_time:.6f} giây")
    print("Thứ tự Counter chưa sắp xếp:", duplicate_codes_counter_raw(sample))
    print("Thứ tự Counter có sắp xếp:", duplicate_codes_counter_sorted(sample))
