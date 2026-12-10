# Tín Hiệu Từ 2099 / Signals From 2099

Mã nguồn trang web song ngữ của Sunny Kepler, đưa lên tại signals2099.com qua GitHub Pages.

## Cấu trúc

| Thư mục, tệp | Nội dung |
|---|---|
| `docs/` | Trang đã dựng sẵn. GitHub Pages lấy trang từ thư mục này. |
| `src/posts/` | Thân bài từng bài, mỗi ngôn ngữ một tệp: `<mã>.vi.html`, `<mã>.en.html` |
| `src/pages/` | Nội dung trang Giới thiệu hai ngôn ngữ |
| `static/` | Font, ảnh, giao diện (`style.css`), hiệu ứng (`site.js`) |
| `build.py` | Dựng toàn bộ trang vào `docs/`. Danh sách bài khai báo ở mục `POSTS`. |
| `covers.py` | Vẽ ảnh minh họa SVG cùng phong cách (nền tối, xanh ngọc, hổ phách) |
| `og.py` | Tạo ảnh chia sẻ Facebook 1200 x 630 cho từng bài |

## Thêm bài mới

1. Đặt thân bài vào `src/posts/<mã>.vi.html` và `src/posts/<mã>.en.html`.
2. Vẽ ảnh bìa trong `covers.py` (hoặc đặt ảnh SVG/JPG vào `static/img/`).
3. Khai báo bài trong `POSTS` của `build.py`: mã số, ngày, loại (truyện hay dự đoán), tần số, tiêu đề, mô tả.
4. Chạy lần lượt `python3 covers.py`, `python3 og.py`, `python3 build.py`.
5. Đẩy thay đổi lên GitHub; trang tự cập nhật sau vài phút.

## Đưa lên mạng bằng GitHub Pages (tổ chức riêng)

Điều khoản GitHub chỉ cho mỗi người một tài khoản cá nhân miễn phí, nên trang này dùng một tổ chức (Organization) miễn phí, tên riêng, do tài khoản GitHub hiện có làm chủ. Danh sách thành viên của tổ chức mặc định ở chế độ riêng tư, người ngoài không thấy tên tài khoản chủ.

1. Đăng nhập GitHub, bấm ảnh đại diện, chọn Your organizations, New organization, chọn gói Free. Đặt tên `signals2099` (nếu đã có người dùng thì chọn `sunnykepler` hoặc tên khác).
2. Trong tổ chức mới, tạo kho công khai tên `signals2099.github.io` (thay `signals2099` bằng tên tổ chức nếu khác).
3. Tải toàn bộ nội dung thư mục này lên kho (trên máy tính: Add file, Upload files, kéo thả cả thư mục). Kiểm tra có thư mục `docs/` và tệp `docs/CNAME`.
4. Vào Settings, Pages. Mục Source chọn Deploy from a branch, nhánh `main`, thư mục `/docs`, bấm Save.
5. Cùng trang Pages, ô Custom domain nhập `signals2099.com`, bấm Save. Làm bước này trước khi sửa DNS.
6. Nên xác minh tên miền: Settings của tổ chức, Pages, Add a domain, nhập `signals2099.com`. GitHub cho một bản ghi TXT, thêm bản ghi đó ở Mắt Bão.
7. Ở trang quản lý DNS của Mắt Bão, thêm:

| Loại | Tên (Host) | Giá trị |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA (tùy chọn) | @ | 2606:50c0:8000::153, 2606:50c0:8001::153, 2606:50c0:8002::153, 2606:50c0:8003::153 |
| CNAME | www | signals2099.github.io. |

Xóa các bản ghi A, CNAME mặc định khác của `@` và `www` nếu Mắt Bão đã tạo sẵn (bản ghi trỏ về trang đỗ tên miền).

8. Chờ DNS cập nhật (có thể tới 24 giờ), quay lại Settings, Pages, tích Enforce HTTPS.

Nguồn: GitHub Docs, Managing a custom domain for your GitHub Pages site; GitHub Terms of Service, mục B (Account Terms).
