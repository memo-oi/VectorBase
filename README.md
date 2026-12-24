# VectorBase

**Trạng thái** — Dự án đang ở giai đoạn khởi tạo. Kho hiện chưa có mã nguồn để chạy thử.

## Mục tiêu đề xuất

VectorBase hướng tới việc tìm kiếm tài liệu theo nghĩa của câu hỏi. Ví dụ, khi người dùng hỏi “Làm sao lấy lại quyền truy cập tài khoản?”, hệ thống có thể trả về đoạn hướng dẫn “Đặt lại mật khẩu” dù hai câu dùng từ khác nhau.

## Phạm vi bản đầu tiên

- [ ] Nhập tài liệu văn bản và chia thành các đoạn có mã định danh riêng.
- [ ] Dùng mô hình embedding để biểu diễn mỗi đoạn dưới dạng vector và lưu kèm nội dung, tên tài liệu và vị trí đoạn.
- [ ] Chuyển câu hỏi thành vector bằng cùng mô hình, sau đó xếp hạng các đoạn theo độ tương đồng cosine.
- [ ] Trả về các đoạn phù hợp nhất kèm nguồn để người dùng đối chiếu.

## Cách kiểm tra kết quả

Chuẩn bị một bộ tài liệu nhỏ và đánh dấu trước đoạn nào trả lời được từng câu hỏi. Với mỗi truy vấn, kiểm tra xem ba kết quả đầu có chứa ít nhất một đoạn đã đánh dấu hay không.

| Câu hỏi thử nghiệm | Đoạn mong đợi |
| --- | --- |
| Tôi quên mật khẩu thì làm thế nào? | Hướng dẫn đặt lại mật khẩu |
| Tôi muốn nhận thông báo ở địa chỉ khác | Cách thay đổi email nhận thông báo |

Ghi lại các truy vấn trả về kết quả sai để so sánh khi thay đổi cách chia đoạn hoặc mô hình embedding.

## Lấy dự án về máy

Chạy các lệnh sau từ thư mục cha nơi bạn muốn lưu dự án. Nếu đã có bản sao trên máy, hãy mở trực tiếp thư mục đó.

```sh
git clone https://github.com/memo-oi/VectorBase.git
cd VectorBase
```
