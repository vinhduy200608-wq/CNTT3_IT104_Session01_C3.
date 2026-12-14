## C3. Ảnh áo đấu và lịch thi đấu của đội bóng khoa

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: ảnh và liên kết, các thuộc tính bắt buộc (Lesson 03)

**Bối cảnh.** Trang của đội bóng khoa Công nghệ mới chỉ có chữ. Đội trưởng muốn thêm ảnh áo đấu và chỗ bấm xem lịch thi đấu ở trang khác. Lần trước ảnh chèn vào bị méo, các dòng chữ nhảy lung tung khi ảnh về chậm; bấm xem lịch xong, người xem mất luôn trang của đội.

**Giao diện mẫu.** Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây (kể cả tên trên tab). Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu C3 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang                                 |
| ---- | ------------------------------------------ |
| 1    | Tên đội                                    |
| 2    | Ảnh áo đấu ngay dưới tên đội, 200 x 150 px |
| 3    | Đoạn giới thiệu lịch tập (có sẵn)          |
| 4    | Một đoạn riêng chứa liên kết               |

Cùng trang đó ở màn hình máy tính 1280 px:
![Giao diện mẫu C3 ở 1280 px](mau/mau_1280.png)

**Yêu cầu.**

- Ảnh áo đấu đặt ngay dưới tên đội, hiện rộng 200 px, không méo; trình duyệt chừa sẵn chỗ khi ảnh chưa về; người dùng trình đọc màn hình biết ảnh vẽ gì.
- Cuối trang có một đoạn văn chứa liên kết "Xem lịch thi đấu" tới `https://example.com/doi-bong/lich-thi-dau`. Lịch mở ở tab mới, và trang mới không điều khiển được tab cũ.

Tệp phát: `C3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/images/ao-dau.png` (ảnh gốc 400 x 300 px).

**Đầu ra.** Tệp `index.html` đã thêm ảnh và liên kết. Ví dụ quan sát ở 390 px:

| Quan sát                  | Giá trị                                 |
| ------------------------- | --------------------------------------- |
| Kích thước ảnh trên trang | 200 x 150 px                            |
| Bấm "Xem lịch thi đấu"    | mở tab mới, tab cũ vẫn là trang của đội |

**Tự kiểm.** Trong thư mục `C3`, chạy `python kiem_tra.py`.
