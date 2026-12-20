# Paint Mini

Ứng dụng vẽ tranh 2D gọn nhẹ được viết bằng **Python** và thư viện chuẩn **Tkinter**, không cần cài đặt thêm bất kỳ thư viện bên thứ ba nào. Dự án được xây dựng trong học phần **Nhập môn Tin học và Lập trình** tại Học viện Công nghệ Bưu chính Viễn thông (PTIT).





## Tính năng nổi bật

- **6 công cụ vẽ trực quan:**
  - `Bút`: Vẽ tự do mượt mà (`capstyle=ROUND`, `smooth=True`).
  - `Tẩy`: Kéo vùng chữ nhật nét đứt màu đỏ để xem trước, sau đó phủ màu nền lên vùng đã chọn.
  - `/` (Đường thẳng): Kéo thả tạo đoạn thẳng theo cỡ nét và màu vẽ hiện tại.
  - `[]` (Hình chữ nhật): Vẽ hình vuông / chữ nhật có xem trước theo thời gian thực.
  - `O` (Hình tròn / elip): Vẽ hình tròn / elip có xem trước theo thời gian thực.
  - `/\` (Hình tam giác): Vẽ tam giác cân dựa trên vùng kéo chuột.
- **3 chế độ tô hình:** `Tô + Viền` (mặc định), `Tô`, và `Viền`.
- **Tùy chỉnh màu sắc linh hoạt:** Hộp thoại chọn màu gốc (`colorchooser`) cho 3 nhóm màu:
  - `Vẽ` (mặc định `#000000`): dùng cho bút vẽ tự do và đường thẳng.
  - `Viền` (mặc định `#000000`): dùng cho viền hình chữ nhật, tròn, tam giác.
  - `Tô` (mặc định `#e74c3c`): dùng cho phần nền bên trong các hình khối.
- **Thanh chỉnh độ dày nét (`Scale`):** Từ `1` đến `20` px (mặc định `2` px).
- **Chọn kích thước giấy vẽ:** Hỗ trợ `640x480`, `800x600` (mặc định), `1024x768`, và `1280x720`.
- **Hoàn tác trọn nét (`Quay lại` / `Ctrl+Z`):** Lưu lịch sử thao tác theo cấu trúc ngăn xếp **Stack (LIFO)** lồng nhau, cho phép xóa trọn một nét vẽ tự do hoặc một hình khối chỉ với một lần nhấn.
- **Xóa toàn bộ (`Xóa hết`):** Làm mới vùng vẽ và xóa lịch sử thao tác theo kích thước giấy hiện tại.

## Ảnh chụp / Video demo

> Bạn có thể tự thay đường dẫn ảnh hoặc GIF demo của mình vào đây sau khi tải lên kho chứa (repository):
> ```markdown
> ![Demo Paint Mini](demo.png)
> ```

## Yêu cầu hệ thống

- **Python 3.x** (đi kèm sẵn `tkinter` trên Windows và macOS).
- **Linux (Ubuntu/Debian):** Nếu gặp lỗi `ModuleNotFoundError: No module named 'tkinter'`, hãy cài thêm gói hệ thống:
  ```bash
  sudo apt-get update && sudo apt-get install python3-tk
  ```

## Cài đặt và chạy ứng dụng

1. Tải mã nguồn về máy:
   ```bash
   git clone https://github.com/<ten-nguoi-dung>/<ten-repo>.git
   cd <ten-repo>
   ```
2. Chạy ứng dụng:
   ```bash
   python paint.py
   ```
   *(Hoặc mở file `paint.py` trong **PyCharm** và nhấn **Run**.)*

## Cấu trúc mã nguồn

```text
.
├── paint.py      # Mã nguồn chính của ứng dụng Paint Mini (101 dòng)
└── README.md     # Tài liệu giới thiệu và hướng dẫn sử dụng
```

### Các hàm chính trong `paint.py`

| Hàm | Vai trò |
| --- | --- |
| `tao_giay(kt)` | Xóa canvas, xóa lịch sử và thiết lập lại kích thước giấy theo định dạng `"RxC"`. |
| `quay_lai()` | Lấy danh sách ID đối tượng cuối cùng từ `lich_su` và xóa khỏi canvas (Undo). |
| `chon_cc(loai)` | Chuyển công cụ đang chọn và làm nổi bật nút tương ứng trên thanh công cụ. |
| `chon_mau(loai)` | Mở hộp thoại `colorchooser.askcolor` và cập nhật màu + ô xem trước. |
| `bat_dau(e)` | Lưu tọa độ bắt đầu khi nhấn chuột trái và khởi tạo bộ đệm nét vẽ mới. |
| `keo_chuot(e)` | Vẽ tự do hoặc cập nhật hình xem trước (`hinh_tam`) khi kéo chuột. |
| `tha_chuot(e)` | Hoàn tất thao tác (hoặc phủ nền cho `Tẩy`) và đẩy nét vẽ vào ngăn xếp `lich_su`. |

## Phím tắt

| Thao tác | Chức năng |
| --- | --- |
| Giữ chuột trái + kéo | Vẽ nét tự do, tạo hình xem trước hoặc khoanh vùng tẩy |
| Thả chuột trái | Chốt hình vẽ / áp dụng vùng tẩy và lưu vào lịch sử hoàn tác |
| `Ctrl + Z` | Hoàn tác thao tác gần nhất (tương đương nút `Quay lại`) |

## Hướng phát triển tiếp theo

- Lưu và mở ảnh (`.png`, `.jpg`, `.ps`).
- Bổ sung công cụ làm lại (`Redo` / `Ctrl+Y`).
- Thêm công cụ chèn chữ (`Text`) và đổ màu vùng khép kín (`Flood Fill`).
- Thay đổi màu nền giấy trực tiếp từ giao diện.

## Thông tin tác giả

- **Sinh viên:** Hoàng Khắc Kỳ
- **Lớp:** T26CQKH01-B (MSSV: `B26DCCN359`)
- **Trường:** Học viện Công nghệ Bưu chính Viễn thông (PTIT) – Khoa Công nghệ Thông tin 1

