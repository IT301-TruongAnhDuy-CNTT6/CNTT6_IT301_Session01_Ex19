# Phân tích và thiết kế: công cụ tra cứu cho chăm sóc khách hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `find_order` | `orders: list[dict]`, `code: str` | `tuple[int, int]`: `(vị_trí_tính_từ_1, số_đơn_đã_xét)` | **Bẫy 1** (gõ thường/thừa khoảng trắng): chuẩn hóa `code` sang chữ hoa vẫn tìm đúng. **Bẫy 3** (không thấy hoặc `orders` rỗng): `(None, len(orders))`. **Bẫy 5**: không sửa `orders`. |
| `count_status` | `orders: list[dict]`, `status: str` | `int`: số đơn có trạng thái khớp (không phân biệt hoa/thường) | **Bẫy 1** (`"đang GIAO"`): vẫn đếm đúng nhờ `.lower()`. **Bẫy 3** (không có đơn khớp hoặc rỗng): `0`. |
| `orders_of` | `orders: list[dict]`, `buyer: str` | `list[str]`: danh sách mã đơn của `buyer` theo đúng thứ tự trong `orders` | **Bẫy 1** (`"An.Nguyen"`): chuẩn hóa chữ thường vẫn khớp. **Bẫy 3** (khách chưa có đơn): `[]`. |
| `duplicate_codes` | `orders: list[dict]` | `list[str]`: các mã xuất hiện từ 2 lần trở lên, xếp tăng dần, mỗi mã 1 lần | **Bẫy 3** (không có mã trùng hoặc `len(orders) < 2`): `[]`. **Bẫy 4** (mã xuất hiện 3+ lần): chỉ ghi đúng 1 lần. **Bẫy 5** (200.000 đơn): chạy dưới 3 giây, không sửa `orders`. |
| `handle` | `orders: list[dict]`, `line: str` | `str`: dòng thông báo kết quả theo mẫu của 4 lệnh `TIM`, `DEM`, `KHACH`, `TRUNG` | **Bẫy 1** (nhiều khoảng trắng, lẫn hoa/thường): tách từ và chuẩn hóa đúng. **Bẫy 2**: dòng trống -> `"Chưa nhập lệnh."`; thiếu tham số -> `"Thiếu thông tin. Cú pháp: ..."` ; lệnh lạ -> `"Lệnh không hợp lệ: <CMD>"`. **Bẫy 3**: thông báo không tìm thấy / chưa có đơn / không có mã trùng. |

## 2. Cách làm, trường hợp tốt nhất và xấu nhất của từng hàm

- **`find_order(orders, code)`**:
  - *Cách làm*: Chuẩn hóa `code` bằng `.strip().upper()`, duyệt tuần tự `orders` từ đầu đến cuối (đánh số từ 1) và dừng ngay khi gặp đơn có `order["code"].upper()` trùng khớp.
  - *Trường hợp tốt nhất*: Mã cần tìm nằm ngay ở phần tử đầu tiên -> chỉ xét 1 đơn, $O(1)$.
  - *Trường hợp xấu nhất*: Mã cần tìm nằm ở cuối danh sách hoặc không tồn tại -> phải xét toàn bộ $n$ đơn, $O(n)$.

- **`count_status(orders, status)`**:
  - *Cách làm*: Chuẩn hóa `status` bằng `.strip().lower()`, duyệt toàn bộ `orders` và tăng biến đếm mỗi khi `order["status"].lower()` khớp.
  - *Trường hợp tốt nhất và xấu nhất*: Luôn phải duyệt hết toàn bộ $n$ đơn để không bỏ sót đơn nào cùng trạng thái -> cả tốt nhất lẫn xấu nhất đều là $O(n)$.

- **`orders_of(orders, buyer)`**:
  - *Cách làm*: Chuẩn hóa `buyer` bằng `.strip().lower()`, duyệt tuần tự toàn bộ `orders` và gom `order["code"]` của các đơn có `order["buyer"].lower()` khớp vào list kết quả (giữ nguyên thứ tự xuất hiện).
  - *Trường hợp tốt nhất và xấu nhất*: Luôn phải duyệt toàn bộ $n$ đơn để thu thập đủ các đơn của khách -> $O(n)$ trong mọi trường hợp.

- **`duplicate_codes(orders)`**:
  - *Cách làm*: Trích xuất danh sách mã đơn sang một list mới và sắp xếp tăng dần bằng `sorted(...)`, sau đó duyệt một vòng để nhặt các mã đứng kề nhau giống hệt nhau (chỉ thêm nếu khác phần tử cuối của kết quả).
  - *Trường hợp tốt nhất và xấu nhất*: Nếu `len(orders) < 2` thì trả về `[]` ngay trong $O(1)$. Khi $n \ge 2$, luôn tốn bước sắp xếp $O(n \log n)$ (Timsort có thể nhanh hơn gần $O(n)$ nếu dữ liệu đã có thứ tự sẵn, và $O(n \log n)$ ở trường hợp tổng quát/xấu nhất).

## 3. duplicate_codes: so sánh hai cách, mã giả

**So sánh hai cách tiếp cận với 200.000 đơn:**
1. *Cách 1 — So từng cặp (hai vòng lặp lồng nhau)*: Với mỗi đơn ở vị trí `i`, duyệt các đơn từ `i + 1` đến `n - 1` để kiểm tra trùng. Độ phức tạp thời gian là $O(n^2)$. Với $n = 200.000$, số phép so sánh lên tới khoảng $\frac{200.000 \times 199.999}{2} \approx 2 \times 10^{10}$ phép toán, mất hàng chục đến hàng trăm giây, chắc chắn vi phạm giới hạn 3 giây.
2. *Cách 2 — Sắp xếp bản sao*: Tạo list mới chỉ chứa mã đơn rồi sắp xếp tăng dần trong $O(n \log n)$, sau đó duyệt tuyến tính $O(n)$ để lọc các phần tử trùng liên tiếp. Với $n = 200.000$, $n \log_2 n \approx 3,5 \times 10^6$ phép toán, thực tế chỉ mất khoảng `0.036` giây, đáp ứng rất tốt yêu cầu dưới 3 giây mà vẫn không dùng `set`/`dict` và không sửa `orders`.

**Lý do chọn:** Chọn **Cách 2 (sắp xếp bản sao)** vì đạt thời gian $O(n \log n)$ (nhanh hơn hàng nghìn lần so với $O(n^2)$ ở 200.000 đơn), đồng thời kết quả thu được tự động có thứ tự tăng dần theo đúng yêu cầu đề bài.

**Mã giả:**
```text
HÀM duplicate_codes(orders):
    NẾU độ_dài(orders) < 2 THÌ TRẢ VỀ []

    sorted_codes <- sắp_xếp([order["code"] với mỗi order trong orders])
    duplicates <- []

    VỚI index TỪ 1 ĐẾN độ_dài(sorted_codes) - 1:
        current <- sorted_codes[index]
        NẾU current == sorted_codes[index - 1] THÌ:
            // Chỗ bảo đảm mỗi mã chỉ ghi một lần:
            // Vì sorted_codes đã sắp xếp nên các mã giống nhau đứng liền nhau;
            // chỉ thêm khi danh sách kết quả đang rỗng hoặc phần tử cuối khác current.
            NẾU (duplicates rỗng) HOẶC (duplicates[-1] != current) THÌ:
                thêm current vào cuối duplicates

    TRẢ VỀ duplicates
```

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `find_order` | $O(n)$ (tốt nhất $O(1)$, xấu nhất $O(n)$) | $O(1)$ |
| `count_status` | $O(n)$ | $O(1)$ |
| `orders_of` | $O(n)$ | $O(k)$ với $k \le n$ là số đơn của khách (tối đa $O(n)$) |
| `duplicate_codes` | $O(n \log n)$ | $O(n)$ |

## Nghiên cứu mở rộng

**dict và Counter:**
`dict` trong Python (và `collections.Counter`, vốn là một lớp con của `dict`) được cài đặt dựa trên cấu trúc **bảng băm (hash table)**. Khi tra cứu hoặc cập nhật một khóa `k`, Python tính giá trị băm `hash(k)` để ánh xạ trực tiếp tới vị trí ô nhớ (bucket) tương ứng trong bảng, thay vì phải duyệt tuần tự từng phần tử từ đầu danh sách. Nhờ cơ chế này, thao tác đọc/ghi theo khóa đạt độ phức tạp trung bình $O(1)$, nên việc đếm tần suất toàn bộ $n$ mã đơn bằng `Counter` chỉ tốn thời gian $O(n)$.

| Cách làm | Thời gian với 200.000 đơn |
|---|---|
| Sắp xếp bản sao (`cskh.py`) | 0.035795 giây |
| Counter (chưa sắp xếp) | 0.037642 giây |
| Counter + `sorted(...)` | 0.034386 giây |

Phiên bản Python và máy đo: Python 3.14.5, Windows 11 (x64), CPU AMD64 Family 25 Model 68 Stepping 1, AuthenticAMD.

**Thứ tự kết quả khi dùng Counter:**
Từ Python 3.7+, `dict` (và `Counter`) giữ **thứ tự chèn khóa lần đầu** chứ không tự sắp xếp khóa theo thứ tự tăng dần. Ví dụ trong `nghien_cuu.py` với `["DH3", "DH1", "DH3", "DH2", "DH1"]`, `Counter` trả về các mã trùng là `['DH3', 'DH1']` thay vì `['DH1', 'DH3']`. Do đó, để bảo đảm đầu ra xếp tăng dần đúng yêu cầu nghiệp vụ, cần gọi thêm `sorted(...)` trên danh sách các mã có số lần xuất hiện $\ge 2$.

**Nguồn đã đọc:**
1. Python Software Foundation — *collections — Container datatypes (`Counter`)*: https://docs.python.org/3/library/collections.html#collections.Counter
2. Python Wiki — *TimeComplexity (`dict` và `list.sort`)*: https://wiki.python.org/moin/TimeComplexity
