# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 02
- **Họ tên:**Lê Hải Nguyên
- **Lớp:**
- **Link repository:**https://github.com/lehainguyen0105/HCM_KS25_CNTT7_CTDL-GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Bệnh nhân rời hàng chờ

> Chấm trực tiếp trên file smilecare/hang_doi.py (phương thức roi_hang).

- [ x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file smilecare/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                                                                                       [100%]
2 passed in 0.04s

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("HS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có HS-111, bệnh nhân đó rời hàng
   roi_hang trả True; to_list() = []; size() = -1; head is None: True; tail is None: True
TH3. Hàng HS-111, HS-222, HS-333; bệnh nhân cuối rời hàng, sau đó thêm HS-444
   roi_hang trả True; to_list() = ['HS-111', 'HS-222']; size() = 1; head is None: False; tail is None: False
   Sau khi thêm HS-444: to_list() = ['HS-111', 'HS-222', 'HS-444']; size() = 2; head is None: False; tail is None: False
TH4. Hàng HS-111, HS-222; gọi roi_hang("HS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['HS-111', 'HS-222']; size() = 1; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng | |
| TH2. Hàng chỉ có 1 bệnh nhân, bệnh nhân đó rời hàng |Sai |size() trả -1 (lệch -1 do enqueue ở Pha 1 chưa tăng _size, trong khi roi_hang giảm _size; phần trả True, to_list() = [], head is None, tail is None đã đúng) |
| TH3. Bệnh nhân cuối rời hàng, sau đó thêm 1 bệnh nhân mới |Sai |size() trả 1 rồi 2 (lệch -1 so với 2 và 3 do enqueue ở Pha 1 chưa tăng _size; phần trả True, to_list(), head, tail đã đúng) |
| TH4. Mã hồ sơ không có trong hàng |Sai | size() trả 1 thay vì 2 do enqueue ở Pha 1 chưa tăng _size (phần trả False, giữ nguyên ['HS-111', 'HS-222'], head, tail đã đúng)|

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) |Trường hợp xấu nhất phải duyệt qua tối đa toàn bộ n node từ đầu đến cuối hàng khi mã nằm ở cuối hoặc không tồn tại |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)|Chỉ cập nhật vài con trỏ liên kết (prev.next, head, tail) và biến đếm kích thước trong thời gian hằng số |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm (vẫn là O(n)), vì bước tốn nhiều thời gian nhất vẫn là duyệt tìm node mang mã hồ sơ cần rời trong danh sách chưa sắp xếp theo giá trị. Con trỏ trỏ về node trước chỉ giúp thao tác gỡ node và cập nhật tail thuận tiện hơn chứ không rút ngắn được bước tìm kiếm tuyến tính O(n)
