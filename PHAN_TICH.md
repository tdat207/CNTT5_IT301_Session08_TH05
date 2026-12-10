# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (xem mới nhất) | số thông báo k (str) | in k thông báo mới nhất, đánh số từ 1 | k <= 0 hoặc không phải số báo Lỗi: Số thông báo phải là số nguyên dương, k lớn hơn số thông báo thì in hết |
| 2 (thêm) | nội dung (str) | Đã thêm. Có n thông báo. | rỗng hoặc dài quá 60 ký tự báo Lỗi: Thông báo phải có từ 1 đến 60 ký tự |
| 3 (xem theo thứ tự) | thứ tự i (str) | in thông báo thứ i | i ngoài 1..n báo Lỗi: Thứ tự phải từ 1 đến n |
| 4 (đo so sánh) | chọn 1 hoặc 2 (str) | bảng thời gian của list và danh sách liên kết | chọn sai báo Lựa chọn không hợp lệ. |
| Menu | số 1 đến 5 (str) | chạy đúng chức năng, bấm 5 để thoát | nhập sai báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

Vào chương trình thì tạo sẵn bảng 5 thông báo, rồi hiện menu cho chọn từ 1 đến 5. Chọn chức năng nào thì gọi hàm của chức năng đó, nhập sai thì in dòng Lỗi rồi quay lại menu chứ không tắt chương trình. Bấm 5 thì in lời cảm ơn rồi thoát.

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | O(n) | O(1) | list phải dời n phần tử sang phải, danh sách liên kết chỉ cần đổi head |
| Đọc vị trí i | O(1) | O(n) | list nhảy thẳng tới ô i, danh sách liên kết phải đi qua từng node từ head |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.14, máy Windows

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm vào đầu | 10.000 | 7.99 | 2.31 |
| Thêm vào đầu | 20.000 | 33.25 (x4.2) | 3.04 (x1.3) |
| Thêm vào đầu | 40.000 | 150.15 (x4.5) | 5.58 (x1.8) |
| Đọc 200 vị trí | 2.000 | 0.010 | 2.06 |
| Đọc 200 vị trí | 4.000 | 0.007 | 4.19 (x2.0) |
| Đọc 200 vị trí | 8.000 | 0.008 | 8.37 (x2.0) |

Nhận xét: thêm vào đầu thì n gấp đôi, list tăng khoảng 4 lần (đúng với O(n^2) khi thêm n lần, mỗi lần dời O(n)), còn danh sách liên kết chỉ tăng khoảng 1.3 đến 1.8 lần (gần như tăng đều, khớp O(n) cho n lần thêm O(1)). Đọc theo vị trí thì list gần như không đổi (rất nhỏ, chỉ nhiễu máy), danh sách liên kết tăng đúng 2 lần mỗi khi n gấp đôi, khớp với O(n).

## 5. Kết luận

Màn hình thông báo của Tiki chủ yếu thêm thông báo mới vào đầu và hiện vài thông báo mới nhất nên nên dùng danh sách liên kết (thêm đầu O(1), duyệt từ head lấy k cái là xong). Còn màn hình hay nhảy tới thông báo thứ i bất kỳ nhiều thì list sẽ nhanh hơn nhiều theo số đo.
