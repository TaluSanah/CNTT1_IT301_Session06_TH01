# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem quầy thuốc | Không có; dùng quầy hiện tại | Mỗi thuốc một dòng theo thứ tự: số thứ tự, mã, tên, số hộp. Cuối cùng in số thuốc, capacity và số lần chép | Quầy rỗng vẫn in trạng thái lưu trữ với size bằng 0. |
| Nhập thuốc | Mã, tên và số hộp dạng chuỗi | Mã đã có thì cộng số hộp và in: Đã cộng thêm <mã>: còn <n> hộp. Mã mới thì thêm cuối quầy và in: Đã thêm mới <mã>: còn <n> hộp. | Mã sai: Mã thuốc phải có dạng LC và 3 chữ số. Số hộp không phải số nguyên dương: Số hộp phải là số nguyên dương. Tên mới rỗng: Tên thuốc không được để trống. Dữ liệu thuốc không bị thay đổi nếu thao tác nhập lỗi. |
| Tra cứu thuốc | Mã thuốc dạng chuỗi | Nếu có: in vị trí, tên, số hộp còn lại và số mã đã so sánh. | Nếu không có: Không có thuốc này (so sánh <k> mã). Tra cứu không phân biệt hoa thường và bỏ khoảng trắng hai đầu. |
| Bán thuốc | Mã thuốc và số hộp cần bán dạng chuỗi | Trừ số hộp trong kho, trả về thông tin thuốc sau khi bán | Không có thuốc: Không có thuốc <MÃ>. Số hộp không phải số nguyên dương: Số hộp phải là số nguyên dương. Bán quá số lượng tồn: Không đủ hàng: còn <n> hộp. Khi lỗi, số lượng thuốc không đổi. |
| Chọn chức năng | Chuỗi nhập tại menu | Chạy chức năng từ 1 đến 5 | Chuỗi không chuyển được thành số: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Số ngoài khoảng: Lựa chọn không hợp lệ. Lựa chọn 5 in Đã đóng quầy. Chúc sức khỏe! và kết thúc. |

Mã thuốc được chuẩn hóa thành chữ hoa. Số hộp nhập phải chuyển được thành số nguyên dương. Khi nhập mã đã có, tên nhập vào được bỏ qua; chỉ mã mới cần tên không rỗng.

## 2. Luồng chương trình

Khởi tạo quầy thuốc mẫu, sau đó lặp menu để xử lý lựa chọn. Xem quầy thì in danh sách và trạng thái lưu trữ; nhập, tra cứu hoặc bán thì đọc dữ liệu, thực hiện nghiệp vụ và báo lỗi nếu dữ liệu không hợp lệ. Sau mỗi thao tác, quay lại menu. Chọn 5 thì in lời chào và kết thúc chương trình.

## 3. Mảng động khi thêm 1 đến 9 thuốc

Capacity ban đầu là 1. Khi thêm một phần tử mà mảng đầy, capacity được nhân đôi; copies tăng theo số phần tử được chép sang vùng mới.

| Lần thêm | size | capacity | copies |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc:

Nếu n lớn hơn 0 và C là capacity cuối cùng, tổng số lần chép là 1 + 2 + 4 + ... + C/2 = C - 1, trong đó C là lũy thừa của 2 nhỏ nhất không bé hơn n. Do đó số lần chép nhỏ hơn 2n. Phần lớn lần append không cần đổi vùng và chạy O(1); một lần append làm đầy mảng cần chép size phần tử nên chạy O(n). Tính trung bình trên nhiều lần thêm, append có chi phí O(1) khấu hao.

## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
|---|---|---|
| Tìm mã ở đầu | O(1) | Chỉ so sánh mã đầu tiên, checks tăng 1. |
| Tìm mã ở cuối | O(n) | So sánh lần lượt n mã trong trường hợp mã cuối. |
| Tìm mã không có | O(n) | Phải so sánh đủ n mã mới kết luận không tìm thấy. |
| append không đổi vùng | O(1) | Gán phần tử vào ô trống kế tiếp và tăng size. |
| append có đổi vùng | O(n) | Tạo vùng gấp đôi và chép n phần tử đang dùng. |
| items | O(n) | Tạo danh sách kết quả chứa đúng size phần tử. |
| receive / sell | O(n) | Cần tìm mã tuyến tính; các thao tác cập nhật sau đó là O(1). |

find chuẩn hóa mã và so sánh lần lượt từ đầu quầy. Mỗi so sánh làm checks tăng đúng 1. Tìm thấy mã đầu tiên cần một so sánh; mã ở cuối hoặc mã không có cần tối đa n so sánh. Vì vậy find có trường hợp tốt nhất O(1), trường hợp xấu nhất O(n), và dùng O(1) bộ nhớ phụ. items cần O(n) bộ nhớ để tạo danh sách kết quả.
