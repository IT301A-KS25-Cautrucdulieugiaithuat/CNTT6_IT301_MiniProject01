# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên: Trương Ngô Quốc Nhật**
- **Lớp: CNTT6**
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** CPU không đọc được trong môi trường chạy; Windows 64 bit, Python 3.14.6

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue cho mỗi hàng | enqueue, dequeue O(1); tìm trùng và roi_hang O(n) | Cần thêm cuối, gọi đầu và xóa biển số ở bất kỳ vị trí nào; linked queue không dùng list hay deque để lưu hàng | List phải dịch phần tử khi bỏ đầu; deque không đáp ứng yêu cầu tự cài LinkedQueue ở FR-01 |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và một biến đếm xe ưu tiên liên tiếp | goi_xe O(1) | Mỗi hàng giữ FIFO riêng; biến đếm giới hạn tối đa ba xe ưu tiên liên tục | Một hàng chung cần tìm xe theo mức pin; ưu tiên tuyệt đối có thể bỏ đói hàng thường |
| Xe rời hàng chờ (FR-07) | Duyệt hai LinkedQueue, ưu tiên tìm hàng ưu tiên trước | O(n) | Chỉ cần tìm và xóa node đầu tiên có biển số tương ứng | List hoặc deque không có thao tác xóa giữa hàng O(1) và sẽ phải dịch hoặc duyệt |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List lưu thứ tự lịch; hai LinkedStack lưu lịch sử và thao tác chờ làm lại | Đặt cuối O(1); hủy và hoàn tác thao tác hủy O(n); push, pop lịch sử O(1) | List giữ thứ tự lượt và vị trí để hoàn tác; hai stack thực hiện đúng quy tắc thao tác gần nhất trước | Chỉ lưu lịch hiện tại không đủ khôi phục thao tác; một stack không thể quản lý riêng Hoàn tác và Làm lại |
| Danh sách 5 xe vừa gọi (FR-06) | deque có giới hạn tối đa 5 phần tử | Thêm xe mới O(1), tự bỏ xe cũ nhất khi đầy | Giữ đúng năm xe gần nhất và thứ tự cũ trước, mới sau | List phải tự xóa phần tử đầu khi vượt giới hạn |
| Tính tiền theo bậc (FR-08) | Đệ quy theo vị trí bậc trong bảng giá | O(b) thời gian và O(b) ngăn xếp lời gọi với b bậc giá | Mỗi lần đệ quy xử lý một bậc, không duyệt kWh bằng vòng lặp | Tính từng kWh không cần thiết; vòng lặp không đúng ràng buộc đệ quy của đề |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới sau tail rồi chuyển tail tới node đó. |
| LinkedQueue.dequeue | O(1) | Lấy head và chuyển head sang node kế tiếp, cập nhật tail nếu hàng rỗng. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ n node để tìm biển số. |
| LichSac.huy_lich | O(n) | Tìm biển số trong lịch và xóa khỏi list có thể phải dịch các phần tử sau nó. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Hoàn tác việc hủy cần chèn biển số lại đúng vị trí trong list. |
| TramSac.xe_den | O(n) | Kiểm tra xe trùng phải duyệt cả hai hàng trước khi thêm. |
| TramSac.goi_xe | O(1) | Chọn hàng theo bộ đếm rồi dequeue một node; deque gần đây có giới hạn năm phần tử. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

Kết quả chức năng 10 trên máy:

    n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
    20000 | 377.8 | 2.1 | 0.8
    40000 | 1517.0 | 4.3 | 1.4
    80000 | 6196.9 | 8.6 | 3.0

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi n gấp đôi từ 20.000 lên 40.000, thời gian list tăng khoảng 4 lần, LinkedQueue tăng 2,0 lần và deque tăng 1,8 lần. Từ 40.000 lên 80.000, list tăng khoảng 4,1 lần, LinkedQueue tăng 2 lần và deque tăng 2,1 lần. Số đo nhỏ có thể dao động theo máy; xu hướng phù hợp với list O(n²), LinkedQueue và deque O(n). Với hàng đợi dài, nên dùng deque trong ứng dụng để có thao tác lấy đầu nhanh và ít mã tự bảo trì; LinkedQueue được giữ để đáp ứng yêu cầu tự cài và học cấu trúc dữ liệu.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với dữ liệu phiên hợp lệ | O(n) | Duyệt mỗi phiên một lần và cộng kWh. Ví dụ các phiên có 10 và 20 kWh thì trả về 30. |
| ai_bo_phien_xong | Sai | O(n²) trong trường hợp xấu do xóa khỏi list trong lúc duyệt | Có thể bỏ sót phiên xong liền nhau và làm thay đổi list đầu vào. Bản sửa bo_phien_xong tạo list mới, giữ thứ tự và chạy O(n). |
| ai_dem_luot | Đúng kết quả, nhưng chậm khi dữ liệu lớn | O(n²) | Với A, B, A, kết quả là A có 2 lượt rồi B có 1 lượt theo thứ tự xuất hiện đầu tiên. Mỗi lượt vừa dò danh sách kết quả vừa đếm lại toàn bộ biển số. |
