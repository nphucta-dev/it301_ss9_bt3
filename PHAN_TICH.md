# Phân tích CellphoneS Pre-order CLI

Danh sách liên kết đơn lưu mã khách trong Node, với head, tail và size. Vị trí bắt đầu từ 1. Mã được chuẩn hóa bằng strip và upper, giả định định dạng KH + đúng ba chữ số.

## Input / Output

| Chức năng | Input | Output và trường hợp lỗi |
|---|---|---|
| Xem toàn bộ | 1, 1 | Chuỗi nối bằng ->, kết thúc None; tổng số khách, kể cả 0 |
| Xem trang | 1, 2, k | Tối đa 3 khách từ k, đánh số thực tế; trang cuối có thể ít hơn 3; danh sách trống báo lỗi; k sai báo giới hạn 1..n |
| Đặt cọc | 2, mã | Thêm cuối, báo mã và vị trí; mã sai hoặc trùng bị từ chối |
| Chèn ưu tiên | 3, mã, k | Kiểm tra mã trước khi hỏi k; chèn tại 1..n+1; sai vị trí báo giới hạn hiện tại |
| Hủy | 4, k | Trả mã bị hủy và vị trí; danh sách trống không hỏi vị trí; sai k báo giới hạn 1..n |
| Thoát | 5 | Tạm biệt và kết thúc |

Menu chính hoặc phụ sai: Lựa chọn không hợp lệ. Vị trí không nguyên, 0 hoặc vượt giới hạn đều bị từ chối, không đổi dữ liệu.

## Luồng chương trình

1. Khởi tạo KH101 đến KH105.
2. In menu, đọc lựa chọn dưới dạng chuỗi.
3. Kiểm tra mã trước vị trí đối với thao tác thêm/chèn; kiểm tra giới hạn trước khi thay đổi danh sách.
4. Gọi phương thức nghiệp vụ; hiển thị kết quả tại main.py.
5. Quay lại menu cho đến khi chọn 5.

## Sơ đồ con trỏ

```text
Chèn đầu:
head -> A -> B <- tail
head -> X -> A -> B <- tail
X.next = head cũ; head = X

Chèn giữa:
head -> A -> B -> C <- tail
head -> A -> X -> B -> C <- tail
X.next = A.next; A.next = X

Chèn cuối:
head -> A -> B <- tail
head -> A -> B -> X <- tail
B.next = X; tail = X; X.next = None

Hủy cuối:
head -> A -> B -> C <- tail
head -> A -> B <- tail
B.next = None; tail = B

Danh sách rỗng khi thêm: head = tail = X.
Hủy node duy nhất: head = tail = None.
Hủy đầu nhiều node: head = head.next; tail giữ nguyên.
```

## Độ phức tạp

| Phương thức | Số bước đi theo next | Thời gian | Bộ nhớ phụ |
|---|---|---|---|
| get(k) | k-1 | O(k), xấu nhất O(n) | O(1) |
| insert_at(k) | k-2 nếu ở giữa; 0 nếu đầu/cuối | O(n) xấu nhất; O(1) đầu/cuối | O(1) |
| remove_at(k) | k-2 để tìm node trước nếu k>1; 0 nếu đầu | O(n) xấu nhất; O(1) đầu | O(1) |
| page(k) | k-1 để đến đầu trang, tối đa 3 bước tiếp | O(k+3), xấu nhất O(n) | O(1) |
| append | 0 | O(1) | O(1) |
| contains | tối đa n node kiểm tra | O(n) | O(1) |

Chèn đầu list Python phải dịch n phần tử O(n); linked list chỉ đổi con trỏ O(1). Tuy nhiên, kiểm tra mã trùng trước khi chèn làm toàn bộ nghiệp vụ mất O(n). Xóa cuối linked list đơn vẫn cần tìm node trước tail. Danh sách lưu n node, O(n) bộ nhớ. to_text tạo chuỗi hiển thị, không dùng list Python làm cấu trúc lưu nghiệp vụ.

## Giả định

Không có bộ khung hoặc bộ kiểm thử gốc. Tên tham số, kiểu trả về và các thông báo không xuất hiện trong đề được tự quy định. kiem_tra.py là bộ kiểm thử tự xây dựng, không phải bộ chấm chính thức.
