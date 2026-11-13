# Đối chiếu đề Planet X and SPHEREx với bản sandbox

> Cập nhật: 14/11/2026. Đối chiếu trang challenge chính thức, hướng dẫn archive IRSA hiện hành, coverage truy vấn live và mã nguồn sandbox.

## Câu trả lời ngắn: đề yêu cầu chuỗi thời gian

Đề yêu cầu người dùng nhập RA/Dec rồi xem **nhiều ảnh của cùng một vùng trời theo các thời điểm khác nhau, như một video**, để dễ nhận ra vật thể thay đổi vị trí. Đây là chuỗi thời gian; đề không yêu cầu ghép nhiều ô trời thành ảnh mosaic không gian. Mosaic của SPHEREx là sản phẩm khác, thường ghép theo trục bước sóng thành khối dữ liệu 102 lớp. Vì thế so sánh A/B là hạt nhân tốt để kiểm tra hai epoch, nhưng một cặp không thay thế được trình phát cả chuỗi.

## Bảng đối chiếu

| Yêu cầu đề bài | Bằng chứng trong sandbox | Trạng thái | Còn cần làm |
| --- | --- | --- | --- |
| Công cụ web công khai xem ảnh SPHEREx | `web/explorer.js` truy vấn IRSA; `web/api/frame.py` dựng cutout | Đáp ứng; endpoint live trả `200 image/png` cho QR3 và DR1 | Kiểm tra cả chuỗi theo thời gian, không chỉ frame đầu |
| Nhập RA/Dec của vùng trời | `web/explorer.js` nhận độ, giờ/phút/giây và có năm preset | Đáp ứng; preset WISE dùng tọa độ nêu trong đề | Chưa xác minh mọi cú pháp tọa độ trên deployment |
| Xem chuỗi nhiều epoch như video | Kết quả xếp theo MJD; player tải tuần tự, dừng được, có thể giữ A/B | Đáp ứng thao tác xem; chưa chứng minh chuyển động | Thiếu đăng ký astrometry theo sao nền và fit quỹ đạo ứng viên |
| Thử trên 5 mục tiêu của đề | Năm preset; coverage và frame live ở bảng dưới | Đáp ứng khả năng tải ảnh ở các release có coverage | QR3 không có dữ liệu WISE tại tọa độ đề; dùng DR1 qua nút chuyển release |
| Theo kịp release archive | Chọn QR3, DR1; API truy vấn collection theo release | Một phần: hai release hiện hành có thể tìm kiếm | Chưa có tự động phát hiện thay đổi collection/metadata |

### Coverage truy vấn đã xác minh

Ngày 14/11/2026, truy vấn `/api/observations` với trường nhìn 0,06°, detector D6 và không giới hạn ngày. Số dưới đây là số hàng có URL ảnh và thời gian quan sát; đây là coverage truy vấn, chưa tự chứng minh frame đã dựng thành công:

| Mục tiêu | QR3 | DR1 | Kiểm tra frame đầu |
| --- | ---: | ---: | --- |
| Barnard’s Star | 21 | Chưa truy vấn | QR3 `200 image/png` |
| Epsilon Indi B | 36 | Chưa truy vấn | QR3 `200 image/png` |
| WISE 0855 | 0 | 45 | DR1 `200 image/png`; dùng tọa độ đề RA 133,795129°, Dec −7,245147° |
| RW Aurigae | 18 | Chưa truy vấn | QR3 `200 image/png` |
| R Draconis | 21 | Chưa truy vấn | QR3 `200 image/png` |

Lỗi dựng ảnh từng trả `invalid_flag_layout` trên cả QR3 và DR1 do FLAGS thiếu thẻ header mô tả layout. Mã đã được sửa theo bit assignment chính thức của IRSA: layout vắng hoàn toàn được chấp nhận ở QR3/DR1; QR2 vẫn yêu cầu layout đúng, và header thiếu một phần hoặc sai bị từ chối. Deployment `6a69dda` đã trả `200 image/png` cho một frame ở cả năm mục tiêu (WISE qua DR1, bốn mục tiêu còn lại qua QR3). Đây xác nhận đường đi dựng frame đầu; chưa phải kiểm thử toàn bộ ảnh trong mỗi chuỗi.

## Thay đổi dữ liệu quan trọng

Tài liệu IRSA hiện hành liệt kê QR3 và DR1 là collection tìm kiếm được qua SIA2. QR2 còn tải trực tiếp được trong giai đoạn chuyển tiếp nhưng không còn tìm kiếm qua SIA2. Sandbox mặc định QR3, hỗ trợ truy vấn QR3/DR1, trả lỗi giải thích khi link cũ yêu cầu tìm QR2; các URL frame QR2 lưu sẵn vẫn được chấp nhận để giữ khả năng đọc dữ liệu cũ. Việc hỗ trợ thêm DR1 cũng đã được mở ở bộ kiểm tra đường dẫn FITS.

Truy vấn có chọn một detector/dải bước sóng và thời gian. Chuỗi phát vì vậy có cùng truy vấn tọa độ, trường nhìn, detector và release; thứ tự dùng MJD quan sát. Frame thiếu thời gian hoặc URL vẫn có thể hiện ở danh sách nhưng không đưa vào phát chuỗi. Mỗi frame được tải khi đến lượt và giữ cache trong phiên để hạn chế băng thông.

## Điểm mạnh thực chất của sản phẩm

- So sánh A/B vẫn là chế độ kiểm tra nhanh: dùng cùng trường chiếu, có thể so trực quan khác biệt giữa hai thời điểm.
- Dữ liệu frame đi qua FITS/WCS, đặt lên một lưới tiếp tuyến chung và hiện đơn vị, mask, pixel thiếu, thời gian, nguồn cùng hash cutout. Đây giúp lần theo cách tạo ảnh thay vì chỉ xem ảnh không rõ nguồn.
- Chuỗi mới làm cho thao tác chính của đề trở nên khả dụng: duyệt liên tục qua nhiều epoch; nút dừng giữ lại frame hiện hành để chọn làm ảnh A hoặc B.
- Giao diện vẫn phân biệt ảnh khác nhau với phát hiện chuyển động. Mã hiện tại không fit astrometry, không đăng ký theo sao nền và không xác nhận vật thể mới.

## Hạng mục tùy chọn của đề và mức đáp ứng

| Hạng mục | Đánh giá hiện tại |
| --- | --- |
| Chọn FoV | Đã có |
| Tọa độ nằm trong URL | Đã có |
| Overlay Gaia/WISE | Có ngữ cảnh ở workspace mẫu WISE; chưa có lớp overlay tổng quát gắn lên mọi truy vấn |
| Metadata và cờ mask | Có một phần; ảnh frame hiển thị pixel dùng được, mask và vùng thiếu |
| Dùng 102 dải / so phổ tại chỗ | Chưa có; hiện chọn một detector mỗi truy vấn |
| Coadd riêng theo 6 detector | Chưa có; phải hiệu chỉnh đáp ứng, WCS, PSF và nhiễu trước khi cộng |
| Cộng/trừ ảnh ở các epoch | Có xử lý/đồ án ngoại tuyến cho một số bộ dữ liệu; chưa có phép trừ tùy ý an toàn trên mọi truy vấn live |
| Phổ tạo ngay trên giao diện | Chưa có |

Các mục trên là **gợi ý tùy chọn**, không phải điều kiện cốt lõi. Chúng cũng không nên được quảng bá là phân tích khoa học đã hiệu chuẩn khi pipeline còn chưa kiểm chứng.

## Hướng mở rộng hợp lý theo thứ tự

1. **Kiểm tra chuỗi đầy đủ trên năm mục tiêu**: phát nhiều epoch đến cuối chuỗi, ghi frame lỗi, khoảng thời gian và query provenance. Mỗi mục tiêu hiện mới có kiểm tra frame đầu; cần xác minh luồng xem toàn bộ chuỗi.
2. **Đăng ký ảnh và chuyển động ứng viên**: căn theo nguồn nền đứng yên, đo centroid qua nhiều frame, ước lượng sai số và hiển thị quỹ đạo ứng viên. Tách rõ ảnh thử nghiệm với kiểm định WCS/PSF/noise để tránh nhầm sai số căn chỉnh thành chuyển động.
3. **Đường cong sáng cho RW Aurigae và R Draconis**: đo thông lượng nhất quán theo aperture/PSF qua epoch và hiển thị sai số; cần xử lý blending, chất lượng frame và hiệu chuẩn trước khi đưa ra kết luận về biến quang.
4. **So sánh đa detector/phổ**: xây dựng cube hoặc phổ theo nguồn, kèm bandpass, thời gian và cờ chất lượng; không chỉ đổi detector rồi ghép pixel có đáp ứng khác nhau.
5. **Overlay Gaia/WISE tổng quát**: cross-match theo tọa độ và epoch, hiện nguồn tham chiếu cùng sai số và nguồn dữ liệu.

## Giới hạn chưa được chứng minh

Coverage và một frame live đã kiểm tra cho năm mục tiêu ở D6 và FoV 0,06°; chưa kiểm tra mọi detector, FoV, khoảng ngày hoặc tất cả frame trong chuỗi. WISE cần DR1 còn bốn mục tiêu có coverage QR3 trong truy vấn này. Mã đặt frame lên lưới WCS TAN chung nhưng không đồng nghĩa với đăng ký astrometry theo sao nền; chưa lập quỹ đạo. Trình phát hỗ trợ duyệt và so ảnh bằng mắt; mọi phát hiện cần phân tích thiên văn độc lập.

## Nguồn chính

- [Challenge chính thức: Planet X and SPHEREx](https://www.spaceappschallenge.org/2026/challenges/planet-x-and-spherex/)
- [IRSA SPHEREx Data Access](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-access/)
- [IRSA SPHEREx mission/archive tools](https://irsa.ipac.caltech.edu/Missions/spherex.html)
- [IRSA SPHEREx Data Products](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-products/)
- [IRSA SPHEREx flag definitions](https://irsa.ipac.caltech.edu/onlinehelp/spherex/spherex/sp.html)
- [IRSA SPHEREx Mosaic tutorial](https://caltech-ipac.github.io/irsa-tutorials/spherex-mosaic/)
