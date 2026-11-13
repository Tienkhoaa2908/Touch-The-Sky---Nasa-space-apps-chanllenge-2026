# Triển khai sandbox riêng

## Vercel

- Project: `nosleepclub-nasa-spherex-sandbox`, mã nguồn từ repo sandbox này, root directory `web/`.
- Production: [nosleepclub-nasa-spherex-sandbox.vercel.app](https://nosleepclub-nasa-spherex-sandbox.vercel.app/).
- `MONGODB_URI` là Secret của project, bật cho **Production** và **Preview**; không cấu hình Development và không đưa giá trị vào Git, log hoặc frontend.
- API dùng Python Functions tại `/api/`. Trang chính là HTML/CSS/JS tĩnh; fit khoa học nặng tiếp tục chạy offline.

## MongoDB Atlas

- Atlas project: `atlas-coral-fence`; cluster Free tại AWS Singapore.
- Database mặc định: `nosleepclub_nasa_spherex_sandbox`. Nếu URI có database path, driver dùng tên trong URI.
- Free cluster hiện có giới hạn 512 MB tổng dữ liệu và index. Không bật gói trả phí hoặc autoscaling cho sandbox này.
- Vercel runtime là bên duy nhất cần đọc `MONGODB_URI`. Không tải Secret về máy cục bộ.

## Dữ liệu demo

Bộ công khai gồm 213 asset, chia thành 426 chunk, tổng 127,478,741 byte ở dạng transport. API chỉ nhận chunk có hash và kích thước khớp manifest đã commit; endpoint nhập chỉ dùng Production và chỉ insert-only.

Permit nhập là document tạm trong `public_asset_import_permits`. Thời hạn tối đa 45 phút chỉ cấp quyền upload. Xóa permit và token sẽ khóa endpoint; các chunk đã nhập vẫn nằm trong `public_asset_chunks` cho đến khi bị xóa hoặc cluster bị xóa, trong giới hạn dung lượng Atlas.

Không dùng database hoặc endpoint nào ngoài project sandbox này cho runtime hay import.