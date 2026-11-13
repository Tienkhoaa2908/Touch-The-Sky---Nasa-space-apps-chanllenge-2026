# Dữ liệu công khai trong MongoDB

## Phạm vi và dung lượng

Chuyển đúng **213 Git blob** dưới `web/data/`: 212.215.160 byte gốc,
127.478.741 byte sau nén transport. Có 426 phần, tối đa 512 KiB/phần.
Một ảnh chẩn đoán cục bộ bị ignore không thuộc danh mục phát hành. Không nhập
`data/raw/`, FITS tải thô, ghi chú riêng, cookie hay các trường dành riêng.
Các FITS/NPZ nhỏ vốn đã công khai trong `web/data/` vẫn được giữ nguyên hash.

Môi trường sandbox dùng MongoDB Atlas Free Plan riêng `atlas-coral-fence`, kết nối duy nhất với project Vercel `nosleepclub-nasa-spherex-sandbox` và database `nosleepclub_nasa_spherex_sandbox`. Mỗi lần import chỉ nhận public asset chunks đã ghim trong manifest.
Ứng dụng dùng database `nosleepclub_nasa_spherex_sandbox` làm tên mặc định nếu
`MONGODB_URI` không có database path; nếu URI có path thì PyMongo dùng tên được
khai báo trong URI.
Chunk giữ dạng base64 để phép chuyển qua HTTP không đổi byte. Manifest có 127,5
MB byte đã nén để truyền; dữ liệu base64 dự kiến khoảng 170 MB trước overhead
BSON/index, dưới giới hạn 512 MB của gói free. Phải xác minh dung lượng thực tế
sau import; cần kiểm tra trực tiếp dung lượng cluster sandbox sau import.

MongoDB áp dụng giới hạn storage, connection, throughput và transfer cho M0;
thêm cluster không tự tăng băng thông Vercel. Tài liệu hiện hành:
[Atlas Free limits](https://www.mongodb.com/docs/atlas/reference/free-shared-limitations/),
[cluster capacity](https://www.mongodb.com/docs/atlas/manage-clusters/).
Không tạo project/cluster trả phí hoặc nhân cluster khi chưa đo nhu cầu.

## Đường đọc

`web/api/_data_manifest.json` ghim hash/size/MIME/encoding/chunk của từng Git blob.
`public_asset_chunks` chỉ chứa các chunk có `_id = SHA-256(payload)`. API không
nhận tên collection hoặc truy vấn Mongo từ client và không đọc review riêng.

URL chưa có phiên bản chuyển hướng đến `v=stored_sha256`, không cache redirect.
URL có phiên bản mới được cache browser/CDN; phiên bản cũ khác manifest bị từ
chối thay vì trả nhầm byte. Metadata chưa có phiên bản và mọi lỗi đều no-store.
JSON/SVG có thể truyền gzip rồi trình duyệt giải nén, hash gốc vẫn nguyên.
Từng phần được xác minh length và SHA ở server trước khi trả.

Vercel giới hạn một phản hồi function ở 4,5 MB. Response trực tiếp tối đa 4 MiB;
ba archive lớn chuyển đến trang tải theo phần. Trình duyệt kiểm từng chunk và
toàn tệp trước khi mở nút Lưu. Không gắn thuộc tính download vào link mở trang
tải. Đây là thay đổi vận chuyển, không tái chạy hoặc cải thiện phép đo khoa học.
[Function limits](https://vercel.com/docs/functions/limitations),
[CDN caching](https://vercel.com/docs/caching/cache-control-headers).

## Hai pha triển khai

1. Thêm reader/importer và cải thiện UX; giữ nguyên `/data/` trên CDN. Không
   kích hoạt `buildCommand`/`outputDirectory` hoặc rewrite trước reconciliation.
2. Nhập đủ, kiểm hash qua reader, thu hồi capability. Sau đó mới dùng
   `python build_public.py`, static output `public/` và rewrite `/data/` sang
   reader. Static output chỉ gồm UI/font/ảnh thiết kế; repo vẫn giữ dataset để
   tái lập và rollback. Source checkout/build vẫn tải repo, không gọi đó là
   giảm toàn bộ source storage hoặc băng thông function.

Cutover `7efcf6b` build thành công (static shell Linux: 615.668 byte), nhưng
wildcard rewrite trả 400 cho canonical `/data/manifest.json`. Smoke bắt lỗi
trước khi tạo review QA; đã rollback về deployment static ngay trước đó,
`2f1442a`, và xác minh manifest HTTP 200. Không xác định chính xác tập query
nội bộ từ rewrite. Bản sửa dùng **213 redirect cụ thể** từ danh mục đã ghim
sang `/api/data?path=...&v=...`, không truyền wildcard qua lớp rewrite.
Generator/check và canonical verifier kiểm đủ từng ánh xạ. Query validation
của reader không được nới lỏng; chưa coi lần cutover đầu là đã giao thành công.

## Nhập và khôi phục

`build_data_manifest --write` chỉ đọc Git blob đã commit, nén deterministic,
và lưu các phần trong ignored `data/raw/asset-migration/`. Manifest ghim SHA-256
và kích thước của từng chunk. Không đưa credential, cookie, review hay `data/raw/`
vào gói nhập.

`migrate_public_data --prepare` tạo token ngẫu nhiên 32 byte cục bộ và một permit
chứa hash token, manifest ID cùng thời điểm phát hành/hết hạn (tối đa 45 phút).
Permit được đặt trong database `nosleepclub_nasa_spherex_sandbox`, collection
`public_asset_import_permits`, trên Atlas Data Explorer. Importer gửi chunk qua
TLS tới Production sandbox; endpoint chỉ chấp nhận đúng chunk đã ghim, tối đa
512 KiB, và chỉ insert-only. Không hỗ trợ URL đích tùy ý.

Thời hạn 45 phút chỉ giới hạn quyền upload. Thu hồi permit và xóa token sẽ khóa
endpoint nhập; chúng không xóa các chunk đã lưu. Chunk còn trong
`public_asset_chunks` cho tới khi được xóa riêng hoặc cluster bị xóa, trong giới
hạn dung lượng Atlas Free.

Import sandbox đã xác nhận **426/426 chunk**, **127.478.741 byte**, không retry.
Receipt importer: `data/raw/asset-migration/import-receipt-ced12fe23833466888205a64b627f82b.json`.
Đối soát đọc lại **213/213 asset** từ Production và so từng byte giải nén cùng
SHA-256 với Git; 607 HTTP requests gồm 213 redirect canonical và 394 phản hồi
MongoDB thành công. Tập lưu là 127.478.741 byte; dữ liệu gốc là 212.215.160 byte.
Receipt: `data/raw/asset-migration/reconciliation-sandbox-20261114.json`.

Sau import và đối soát, permit hash-only đã bị xóa khỏi Atlas Data Explorer;
collection hiện hiển thị 0 document. Token và tệp permit cục bộ cũng đã bị xóa,
nên capability upload tạm thời không còn dùng được. Các chunk trong
`public_asset_chunks` vẫn được giữ nguyên để ứng dụng đọc và để rollback.
Giữ receipt bất biến trong cache ignored. Không tự động xóa chunk hoặc dọn dữ liệu
cũ khi cần rollback.
