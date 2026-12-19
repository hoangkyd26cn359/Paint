# Paint Mini (Python Tkinter)

Ứng dụng vẽ mini được xây dựng bằng Python và thư viện chuẩn `tkinter`. Dự án hướng đến mã nguồn tối giản, dễ đọc, dễ hiểu và phù hợp cho người mới học Python hoặc làm đồ án môn học.

## Tính năng chính

* **6 công cụ vẽ:**
  * `Bút`: Vẽ nét tự do mượt mà (`capstyle=ROUND`, `smooth=True`).
  * `Tẩy`: Khoanh vùng cần xóa bằng khung nét đứt và tô đè màu nền.
  * `Đường thẳng (/)`: Kéo thả để vẽ đường thẳng.
  * `Hình chữ nhật ([])`: Vẽ hình vuông hoặc hình chữ nhật tự do.
  * `Hình tròn / Elip (O)`: Vẽ hình tròn hoặc hình elip tự do.
  * `Tam giác (/\)`: Vẽ tam giác cân theo vùng kéo chuột.
* **3 kiểu vẽ hình:** Tùy chọn nhanh qua menu thả xuống gồm `Tô + Viền`, `Tô`, và `Viền`.
* **Quản lý 3 màu độc lập:** Chọn màu riêng cho nét `Vẽ` (mặc định đen), `Viền` (mặc định đen), và màu `Tô` (mặc định đỏ `#e74c3c`) kèm ô xem trước trực tiếp.
* **Tùy chỉnh kích thước:**
  * Thanh trượt chỉnh độ dày nét vẽ từ `1` đến `20`.
  * Menu đổi kích thước giấy vẽ: `640x480`, `800x600`, `1024x768`, `1280x720`.
* **Hoàn tác & Làm mới:**
  * Nút `Quay lại` (hoặc phím tắt `Ctrl + Z`) sử dụng cấu trúc dữ liệu Stack (`lich_su`) để xóa trọn vẹn từng nét bút hoặc từng hình vẽ gần nhất.
  * Nút `Xóa hết` làm trắng toàn bộ giấy vẽ và đặt lại lịch sử.

## Công nghệ sử dụng

* **Ngôn ngữ:** Python 3
* **Thư viện:** `tkinter` (tích hợp sẵn trong Python, không cần cài đặt thêm gói bên ngoài)

## Cài đặt và chạy chương trình

1. Đảm bảo máy tính đã cài đặt **Python 3**.
2. Tải mã nguồn về máy (hoặc sao chép file `paint.py`).
3. Mở Terminal / Command Prompt tại thư mục chứa file và chạy lệnh:

```bash
python paint.py
```

## Cấu trúc mã nguồn

* `tao_giay(kt)`: Xóa toàn bộ Canvas, cập nhật kích thước giấy theo định dạng `"RxC"` và làm rỗng danh sách `lich_su`.
* `quay_lai()`: Lấy nét vẽ cuối cùng từ ngăn xếp `lich_su` (`pop()`) và xóa khỏi Canvas.
* `chon_cc(loai)`: Đổi công cụ vẽ và làm nổi bật nút đang được chọn trên thanh công cụ.
* `chon_mau(loai)`: Mở hộp thoại chọn màu hệ thống và cập nhật ô màu xem trước.
* `bat_dau(e)`: Ghi nhận tọa độ điểm bắt đầu khi nhấn chuột trái.
* `keo_chuot(e)`: Xử lý vẽ nét bút liên tục hoặc tạo hình xem trước (`hinh_tam`) khi kéo chuột.
* `tha_chuot(e)`: Chốt thao tác tẩy/vẽ hình và lưu vào `lich_su` để phục vụ hoàn tác.

## Tác giả

Dự án học tập cá nhân - xây dựng với mục tiêu mã nguồn gọn nhẹ và dễ tiếp cận.
