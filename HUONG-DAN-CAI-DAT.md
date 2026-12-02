# Hướng dẫn đưa landing page lên mạng (khoảng 10 phút)

Trong thư mục này có 2 tệp:
- **Index.html** – giao diện trang landing
- **Code.gs** – phần nhận thông tin, ghi vào Google Sheet và trả link tài liệu

## Bước 1. Tạo Google Sheet
1. Vào https://sheets.new → đặt tên, ví dụ: **Đăng ký tài liệu AI 2422**.

## Bước 2. Mở Apps Script
1. Trong Google Sheet, bấm menu **Tiện ích mở rộng → Apps Script**.
2. Xoá hết nội dung trong tệp `Mã.gs` (Code.gs), dán toàn bộ nội dung tệp **Code.gs** vào.
3. Bấm dấu **＋** cạnh chữ "Tệp" → chọn **HTML** → đặt tên đúng là **Index** (không gõ .html).
   Xoá nội dung mẫu, dán toàn bộ nội dung tệp **Index.html** vào.
4. Bấm biểu tượng 💾 Lưu.

## Bước 3. Điền link của chị
Trong `Code.gs`, phần **CẤU HÌNH** ở đầu tệp:
- `LINK_NHOM`: link nhóm Facebook (đã điền sẵn).
- `ID_ANH_QR` (không bắt buộc): ảnh QR nhóm đã gắn sẵn trong trang; chỉ khi muốn đổi ảnh khác mới tải ảnh lên Drive,
  chia sẻ "Bất kỳ ai có đường liên kết", rồi dán ID ảnh. Để trống thì dùng ảnh QR đã gắn sẵn.
- `LINK_TAI_LIEU`: dán link thư mục Drive của từng lớp 1 → 12.
  ⚠️ Mỗi thư mục cần chia sẻ **"Bất kỳ ai có đường liên kết – Người xem"**.

## Bước 4. Chạy thử để cấp quyền
1. Ở thanh trên, chọn hàm **chayThu** → bấm **▶ Chạy**.
2. Google hỏi quyền → chọn tài khoản → **Nâng cao → Đi tới… (không an toàn)** → **Cho phép**.
   (Đây là script của chính chị nên Google cảnh báo vậy, không sao.)
3. Quay lại Google Sheet sẽ thấy trang tính **DangKy** có sẵn tiêu đề cột.

## Bước 5. Xuất bản thành trang web
1. Bấm **Triển khai → Tùy chọn triển khai mới**.
2. Bánh răng ⚙ → chọn **Ứng dụng web**.
3. **Thực thi với tư cách:** Tôi · **Người có quyền truy cập:** Bất kỳ ai.
4. Bấm **Triển khai** → sao chép **URL ứng dụng web** (dạng `https://script.google.com/macros/s/.../exec`).
   Đây chính là link landing page để đăng lên Facebook, nhóm cộng đồng.

## Khi sửa nội dung sau này
Sửa xong → **Triển khai → Quản lý các bản triển khai → ✏ Chỉnh sửa → Phiên bản: Phiên bản mới → Triển khai**.
Link giữ nguyên, không phải gửi lại.

## Dữ liệu đổ về đâu?
Trang tính **DangKy** trong Google Sheet, mỗi lượt tải là 1 dòng:
Thời gian · Họ và tên · Số điện thoại · Email · Tỉnh/Thành · Cấp học · Lớp.

## Muốn link đẹp hơn?
Có thể rút gọn link bằng bit.ly, hoặc nhúng vào Google Sites / tên miền riêng — nhờ Claude làm tiếp.
