# PHÂN TÍCH BÀI TẬP SESSION 09 - EX07

## 1. Phân tích lỗi

### Câu 1: Chạy tay kịch bản với mã hiện tại

Mã hiện tại sử dụng:

- `append()` để thêm yêu cầu.
- `append()` để thêm yêu cầu gấp.
- `pop()` để lấy yêu cầu.

Diễn biến hàng chờ (từ trái sang phải):

| Thao tác | waiting |
|---|---|
| Khởi tạo | [] |
| add("YC01") | ['YC01'] |
| add("YC02") | ['YC01', 'YC02'] |
| add("YC03") | ['YC01', 'YC02', 'YC03'] |
| add_urgent("GAP1") | ['YC01', 'YC02', 'YC03', 'GAP1'] |
| serve() | ['YC01', 'YC02', 'YC03'] |
| serve() | ['YC01', 'YC02'] |
| serve() | ['YC01'] |

Hàng đang hoạt động như một Stack (ngăn xếp) vì thêm và lấy phần tử ở cùng một đầu.

### Câu 2: Vì sao GAP1 vẫn được phục vụ đầu tiên?

GAP1 được thêm sau cùng bằng `append()`, sau đó hàm `serve()` dùng `pop()` lấy phần tử cuối.

Vì vậy GAP1 được phục vụ đầu tiên nhưng chỉ là do tình cờ được thêm sau cùng, không phải do được ưu tiên đúng cách.

Nếu thêm một yêu cầu thường YC04 sau GAP1, YC04 sẽ được phục vụ trước GAP1 vì nó nằm cuối hàng.

### Câu 3: Sửa serve và add_urgent

Sửa `add_urgent()`:

```python
def add_urgent(self, code):
    self.waiting.appendleft(code)
```

Sửa `serve()`:

```python
def serve(self):
    if not self.waiting:
        return None

    code = self.waiting.popleft()
    self.recent.appendleft(code)
    return code
```

Với hai yêu cầu gấp G1 rồi G2:

- G1 được thêm trước.
- G2 được thêm sau nhưng đứng trước G1.
- G2 được phục vụ trước G1.

Điều này đúng đặc tả vì yêu cầu gấp đến sau đứng trước yêu cầu gấp đến trước.

### Câu 4: Xử lý hàng rỗng

Khi hàng chờ rỗng, `serve()` trả về `None`.

Không nên thêm `None` vào danh sách `recent` vì None không phải mã yêu cầu đã được phục vụ.

Do đó cần kiểm tra hàng rỗng trước khi lấy phần tử và cập nhật recent.

### Câu 5: Hoạt động của recent

`recent` được khai báo:

```python
self.recent = deque(maxlen=3)
```

Khi sử dụng `appendleft()`, mã mới nhất được đưa lên đầu.

Khi đủ 3 phần tử, phần tử cũ nhất ở cuối tự động bị loại bỏ.

Nếu đổi sang `append()`:

- Mã mới nhất sẽ nằm ở cuối.
- Mã cũ nhất nằm ở đầu.
- Cần đổi `recent_list()` thành:

```python
def recent_list(self):
    return list(reversed(self.recent))
```

### Câu 6: Bốn bộ dữ liệu kiểm thử

**Bộ 1: Hàng rỗng**

```python
desk = SupportDesk()
desk.serve()
```

Kết quả mong đợi: `None`.

Recent: `[]`.

**Bộ 2: Chỉ có yêu cầu gấp**

```python
desk = SupportDesk()
desk.add_urgent("G1")
desk.add_urgent("G2")
desk.add_urgent("G3")
```

Kết quả phục vụ:

```python
G3, G2, G1
```

**Bộ 3: Phục vụ 5 lượt rồi xem gần nhất**

```python
desk = SupportDesk()

for code in ["YC01", "YC02", "YC03", "YC04", "YC05"]:
    desk.add(code)

for _ in range(5):
    desk.serve()
```

Kết quả recent:

```python
["YC05", "YC04", "YC03"]
```

**Bộ 4: Xen kẽ thêm và phục vụ**

```python
desk = SupportDesk()
desk.add("YC01")
desk.add("YC02")
desk.serve()
desk.add_urgent("G1")
desk.add("YC03")
```

Thứ tự phục vụ tiếp theo:

```python
G1, YC02, YC03
```

Recent sau khi phục vụ hết:

```python
["YC03", "YC02", "G1"]
```

### Câu 7: Độ phức tạp Big-O

| Thao tác | Độ phức tạp |
|---|---|
| add() | O(1) |
| add_urgent() | O(1) |
| serve() | O(1) |
| recent_list() | O(1) đối với số phần tử cố định 3 |

Các thao tác thêm và lấy phần tử ở hai đầu deque đều có độ phức tạp O(1).

## 2. Kết luận

Sau khi sửa chương trình:

- Yêu cầu thường được thêm vào cuối hàng.
- Yêu cầu gấp được thêm vào đầu hàng.
- Phục vụ bằng `popleft()` để đảm bảo đúng thứ tự.
- Hàng rỗng trả về None, không gây lỗi.
- Recent luôn lưu 3 yêu cầu gần nhất theo thứ tự mới nhất trước.

Chương trình sử dụng deque đúng theo đặc tả và có hiệu suất O(1) cho các thao tác chính.