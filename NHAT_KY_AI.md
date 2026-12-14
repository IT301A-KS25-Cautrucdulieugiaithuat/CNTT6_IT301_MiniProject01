# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Codex |  | Hỗ trợ hoàn thành nhóm B theo tài liệu của SRS |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | Hai phiên có 10 và 20 kWh cho kết quả 30 | Duyệt đủ từng phiên một lần và cộng đúng tổng. |
| ai_bo_phien_xong | Loại bỏ bản hiện tại, dùng bo_phien_xong | Ba phiên lần lượt xong, xong, đang_sac: hàm AI trả cả phiên xong thứ hai và sửa list đầu vào; bản sửa chỉ trả phiên đang_sac, list đầu vào vẫn có ba phiên | Xóa phần tử trong lúc duyệt làm chỉ số duyệt bị nhảy, nên bỏ sót phần tử xong liên tiếp. Bản sửa tạo list mới và duyệt một lần. |
| ai_dem_luot | Giữ cho yêu cầu hiện tại | A, B, A cho kết quả A có 2 lượt, B có 1 lượt | Kết quả và thứ tự đầu tiên đúng, không dùng dict hoặc set. Cách làm O(n²), nên cần thay nếu sau này danh sách lượt lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Trong ai_bo_phien_xong, thử danh sách gồm phiên A trạng thái xong, phiên B trạng thái xong và phiên C trạng thái đang_sac. Hàm vừa xóa trực tiếp trên list đầu vào vừa bỏ qua phiên B do list ngắn lại khi đang duyệt. Kết quả sai còn phiên B và C, trong khi yêu cầu chỉ giữ phiên C và không được sửa list cũ. Bản bo_phien_xong duyệt list đầu vào, thêm các phiên chưa xong vào list kết quả mới; chạy thử cho kết quả chỉ còn phiên C và độ dài list ban đầu vẫn là ba.
