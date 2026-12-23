
# Phân tích và thiết kế: Vietjet Boarding CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem thứ tự lên máy bay | Không cần nhập thêm | Danh sách khách theo thứ tự ưu tiên | Không còn khách chờ |
| Check-in | Mã vé, nhóm, ghế | Đã check-in <mã vé> | Mã vé sai, mã vé trùng, nhóm sai, ghế sai hoặc ghế đã có người |
| Mời khách lên máy bay | Số khách k cần mời | Mời lên máy bay: <mã>, <mã> | Số khách phải từ 1 đến n |
| Thoát | Chọn 4 | Còn n khách chờ. Tạm biệt! | Không có |

### Các trường hợp kiểm tra dữ liệu

- Mã vé:
  - Hợp lệ: VJ1007, vj1007.
  - Không hợp lệ: VN1008, VJ123, VJ12345.
  - Mã vé đã tồn tại: báo `Hành khách đã check-in: <mã>`.

- Nhóm:
  - Hợp lệ: Hỗ trợ đặc biệt, SkyBoss, Thường.
  - Không phân biệt chữ hoa, chữ thường.
  - Không hợp lệ: VIP.
  - Báo `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`.

- Ghế:
  - Hợp lệ: 31F, 25d.
  - Hàng ghế từ 1 đến 40, chữ từ A đến F.
  - Không hợp lệ: 0A, 41A, 12G, A12, 12.
  - Ghế đã có người: báo `Ghế <ghế> đã có người`.

- Mời khách:
  - k phải là số nguyên.
  - k nhỏ hơn 1.
  - k lớn hơn số khách đang chờ.
  - Các trường hợp trên đều báo `Số khách phải từ 1 đến n`.
  - Khi mời hết khách, danh sách chờ trở thành danh sách rỗng.

## 2. Luồng chương trình

### 2.1. Khởi động

1. Tạo danh sách hành khách bằng `make_passengers()`.
2. Hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Thực hiện chức năng tương ứng.
5. Sau khi thực hiện xong, quay lại menu.
6. Nếu chọn 4 thì kết thúc chương trình.

### 2.2. Check-in

1. Nhận mã vé, nhóm và ghế.
2. Chuyển mã vé thành chữ hoa.
3. Kiểm tra mã vé có đúng dạng VJ và 4 chữ số không.
4. Kiểm tra nhóm bằng hàm `group_rank()`.
5. Kiểm tra ghế bằng hàm `parse_seat()`.
6. Kiểm tra mã vé đã tồn tại chưa.
7. Kiểm tra ghế đã có người chưa.
8. Nếu tất cả hợp lệ, thêm hành khách vào danh sách.
9. Nếu có lỗi, phát sinh ValueError để chương trình menu in thông báo.

### 2.3. Xem thứ tự lên máy bay

1. Tạo bản sao danh sách hành khách.
2. Dùng Insertion Sort để sắp xếp bản sao.
3. Trả về danh sách mới đã sắp xếp.
4. In thứ tự lên máy bay.
5. Không thay đổi danh sách check-in ban đầu.

### 2.4. Mời khách lên máy bay

1. Nhận số lượng khách cần mời.
2. Kiểm tra k có phải số nguyên và nằm trong khoảng từ 1 đến số khách chờ không.
3. Lấy danh sách đã sắp xếp bằng `boarding_order()`.
4. Chọn k khách đầu tiên.
5. Lấy mã vé của các khách được chọn.
6. Xóa các khách đó khỏi danh sách chờ.
7. Trả về danh sách mã vé để chương trình in thông báo.

## 3. Khóa so sánh ba tiêu chí

Thứ tự ưu tiên có ba tiêu chí:

1. Nhóm hành khách:
   - Hỗ trợ đặc biệt: hạng 0.
   - SkyBoss: hạng 1.
   - Thường: hạng 2.
   - Hạng nhỏ hơn được ưu tiên trước.

2. Hàng ghế:
   - Hàng lớn hơn được ưu tiên trước.
   - Ví dụ: hàng 31 đứng trước hàng 12.

3. Chữ ghế:
   - Chữ nhỏ hơn được ưu tiên trước.
   - Ví dụ: A đứng trước F.

### Cách tạo khóa so sánh

Sử dụng tuple:

`(group_rank, -row, letter)`

Trong đó:
- `group_rank`: thứ tự nhóm tăng dần.
- `-row`: đổi dấu hàng ghế để hàng lớn đứng trước.
- `letter`: chữ ghế tăng dần.

Ví dụ:

| Hành khách | Khóa so sánh |
|---|---|
| VJ1004 - Hỗ trợ đặc biệt - 18B | (0, -18, B) |
| VJ1002 - SkyBoss - 2A | (1, -2, A) |
| VJ1005 - Thường - 31A | (2, -31, A) |
| VJ1003 - Thường - 31F | (2, -31, F) |

Khi so sánh hai tuple theo thứ tự tăng dần:
- So sánh nhóm trước.
- Nếu cùng nhóm thì so sánh hàng ghế.
- Nếu cùng hàng thì so sánh chữ ghế.

Nhờ đổi dấu hàng ghế, không cần viết điều kiện sắp xếp riêng cho từng trường hợp.

## 4. Insertion Sort

### 4.1. Ý tưởng

Insertion Sort chia danh sách thành hai phần:
- Phần bên trái đã được sắp xếp.
- Phần bên phải chưa được sắp xếp.

Mỗi lượt lấy một hành khách ở phần chưa sắp xếp, so sánh với các hành khách bên trái và dịch chuyển những hành khách có khóa lớn hơn sang phải.

Sau đó chèn hành khách đang xét vào đúng vị trí.

### 4.2. Các bước thực hiện

1. Tạo bản sao danh sách hành khách.
2. Bắt đầu từ phần tử thứ hai.
3. Lưu hành khách hiện tại vào biến `current`.
4. Tính khóa so sánh của hành khách hiện tại.
5. So sánh với hành khách đứng trước.
6. Nếu khóa của hành khách đứng trước lớn hơn, dịch hành khách đó sang phải.
7. Tiếp tục so sánh ngược về bên trái.
8. Chèn `current` vào vị trí thích hợp.
9. Lặp lại cho đến hết danh sách.
10. Trả về danh sách đã sắp xếp.

### 4.3. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo bản sao danh sách]
    B --> C[Đặt i = 1]
    C --> D{i < số khách?}
    D -- Không --> K[Trả về danh sách đã sắp xếp]
    D -- Có --> E[Lưu current = danh sách i]
    E --> F[Đặt j = i - 1]
    F --> G{j >= 0 và khóa trước > khóa current?}
    G -- Có --> H[Dịch phần tử trước sang phải]
    H --> I[Giảm j đi 1]
    I --> G
    G -- Không --> J[Chèn current vào vị trí j + 1]
    J --> L[Tăng i lên 1]
    L --> D
    K --> M([Kết thúc])
```

### 4.4. Chạy tay trên 6 khách mẫu

Danh sách ban đầu theo thứ tự check-in:

| Mã vé | Nhóm | Ghế |
|---|---|---|
| VJ1001 | Thường | 12C |
| VJ1002 | SkyBoss | 2A |
| VJ1003 | Thường | 31F |
| VJ1004 | Hỗ trợ đặc biệt | 18B |
| VJ1005 | Thường | 31A |
| VJ1006 | SkyBoss | 1C |

**Ban đầu:**

`[VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006]`

**Lượt 1: Xét VJ1002**

VJ1002 thuộc SkyBoss, được ưu tiên trước VJ1001 thuộc nhóm Thường.

Dịch VJ1001 sang phải và chèn VJ1002 vào đầu danh sách.

`[VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006]`

**Lượt 2: Xét VJ1003**

VJ1003 thuộc nhóm Thường, cùng nhóm với VJ1001.

Hàng 31 lớn hơn hàng 12 nên VJ1003 đứng trước VJ1001.

`[VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006]`

**Lượt 3: Xét VJ1004**

VJ1004 thuộc nhóm Hỗ trợ đặc biệt nên đứng trước tất cả khách còn lại.

`[VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006]`

**Lượt 4: Xét VJ1005**

VJ1005 thuộc nhóm Thường, hàng 31.

VJ1005 đứng sau VJ1003 vì cùng hàng 31 nhưng chữ A đứng trước F.

`[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006]`

**Lượt 5: Xét VJ1006**

VJ1006 thuộc nhóm SkyBoss, hàng 1.

VJ1006 đứng sau VJ1002 vì cùng nhóm nhưng hàng 1 nhỏ hơn hàng 2.

`[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]`

### 4.5. Kết quả cuối cùng

| Thứ tự | Mã vé | Nhóm | Ghế |
|---|---|---|---|
| 1 | VJ1004 | Hỗ trợ đặc biệt | 18B |
| 2 | VJ1002 | SkyBoss | 2A |
| 3 | VJ1006 | SkyBoss | 1C |
| 4 | VJ1005 | Thường | 31A |
| 5 | VJ1003 | Thường | 31F |
| 6 | VJ1001 | Thường | 12C |

Danh sách kết quả đúng với yêu cầu nghiệp vụ.

## 5. Độ phức tạp

- Trường hợp tốt nhất: O(n), khi danh sách đã gần như được sắp xếp.
- Trường hợp trung bình: O(n²).
- Trường hợp xấu nhất: O(n²).
- Bộ nhớ phụ: O(n) do tạo bản sao danh sách.

Insertion Sort phù hợp với bài toán này vì danh sách khách check-in thường gần như đã được sắp xếp.
```

## 4. Chạy kiểm tra

Trong VS Code, mở Terminal tại thư mục bài tập và chạy:

```powershell
python kiem_tra.py
```

Kết quả mong đợi:

```text
ĐẠT      | Ghế, nhóm, check-in
ĐẠT      | Thứ tự lên máy bay trên bản chép
ĐẠT      | Mời k khách lên máy bay
ĐẠT      | Chạy thử main.py theo kịch bản phím
Kết quả: 4/4 mục đạt
```

**Lưu ý:** Đây là kết quả mong đợi theo logic của code, chưa phải kết quả chạy thực tế trên máy của bạn. Hãy chạy `python kiem_tra.py` để xác nhận.

Nếu có mục `CHƯA ĐẠT` hoặc `LỖI`, gửi nguyên phần kết quả Terminal cho tôi; mình sẽ sửa đúng lỗi đó, không viết lại những phần đang đạt.