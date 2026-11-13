# Đối chiếu đề Planet X and SPHEREx với bản sandbox

> Cập nhật: 14/11/2026. Đối chiếu trang challenge chính thức, hướng dẫn archive IRSA hiện hành, coverage truy vấn live và mã nguồn sandbox.

## Câu trả lời ngắn: đề yêu cầu chuỗi thời gian

Đề yêu cầu người dùng nhập RA/Dec rồi xem **nhiều ảnh của cùng một vùng trời theo các thời điểm khác nhau, như một video**, để dễ nhận ra vật thể thay đổi vị trí. Đây là chuỗi thời gian; đề không yêu cầu ghép nhiều ô trời thành ảnh mosaic không gian. Mosaic của SPHEREx là sản phẩm khác, thường ghép theo trục bước sóng thành khối dữ liệu 102 lớp. Vì thế so sánh A/B là hạt nhân tốt để kiểm tra hai epoch, nhưng một cặp không thay thế được trình phát cả chuỗi.

## Bảng đối chiếu

| Yêu cầu đề bài | Bằng chứng trong sandbox | Trạng thái | Còn cần làm |
| --- | --- | --- | --- |
| Công cụ web công khai xem ảnh SPHEREx | `web/explorer.js` truy vấn IRSA; `web/api/frame.py` dựng cutout | Có; lỗi header FLAGS đã sửa trong mã, chờ kiểm tra deployment | Xác nhận ảnh QR3 và DR1 trả PNG trên production sandbox |
| Nhập RA/Dec của vùng trời | `web/explorer.js` nhận độ, giờ/phút/giây và có năm preset | Đáp ứng; preset WISE dùng tọa độ nêu trong đề | Kiểm tra live frame sau bản sửa API |
| Xem chuỗi nhiều epoch như video | Kết quả xếp theo MJD; player tải tuần tự, dừng được, có thể giữ A/B | Đáp ứng thao tác xem; chưa chứng minh chuyển động | Thiếu đăng ký astrometry theo sao nền và fit quỹ đạo ứng viên |
| Thử trên 5 mục tiêu của đề | Năm preset và coverage IRSA ở bảng dưới | Một phần: bốn mục tiêu có QR3; WISE có DR1 | Coverage QR3 của WISE tại tọa độ đề trống; CTA cho phép thử DR1; xác nhận frame sau deploy |
| Theo kịp release archive | Chọn QR3, DR1; API truy vấn collection theo release | Một phần: hai release hiện hành có thể tìm kiếm | Chưa có tự động phát hiện thay đổi collection/metadata |

### Coverage truy vấn đã xác minh

Ngày 14/11/2026, truy vấn `/api/observations` với trường nhìn 0,06°, detector D6 và không giới hạn ngày. Số dưới đây là số hàng có URL ảnh và thời gian quan sát; đây là coverage truy vấn, chưa tự chứng minh frame đã dựng thành công:

| Mục tiêu | QR3 | DR1 | Ghi chú |
| --- | ---: | ---: | --- |
| Barnard’s Star | 21 | Chưa truy vấn | Có nhiều epoch QR3 để thử phát |
| Epsilon Indi B | 36 | Chưa truy vấn | Có nhiều epoch QR3 để thử phát |
| WISE 0855 | 0 | 45 | Dùng tọa độ chính thức của đề: RA 133,795129°, Dec −7,245147°; QR3 chưa có coverage ở vùng này |
| RW Aurigae | 18 | Chưa truy vấn | Có nhiều epoch QR3 để thử phát |
| R Draconis | 21 | Chưa truy vấn | Có nhiều epoch QR3 để thử phát |

Lỗi dựng ảnh được tái hiện live trên cả QR3 và DR1: endpoint `/api/frame` trả `invalid_flag_layout` vì FLAGS không có thẻ header `MP_SOURCE` và `MP_FULLSAMPLE`. Theo bảng cờ IRSA, vị trí bit SOURCE=21 và FULLSAMPLE=12 vẫn xác định; các thẻ header chỉ mô tả lại layout. Bản sửa cho phép layout vắng hoàn toàn ở QR3/DR1, vẫn bắt buộc layout đúng ở QR2 và từ chối header thiếu một phần hoặc sai. Chưa đánh dấu lỗi này là đã sửa xong cho đến khi deployment mới trả PNG thành công trên cả hai release.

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

1. **Bộ mẫu có kiểm chứng độ phủ**: truy vấn DR1/QR3 cho từng mục tiêu, chọn detector và khoảng thời gian có tối thiểu vài epoch; lưu query provenance và hiện rõ mục tiêu nào chưa có coverage. Đây là cách kiểm tra phần “test on” đáng tin hơn việc chỉ có preset.
2. **Đăng ký ảnh và chuyển động ứng viên**: căn theo nguồn nền đứng yên, đo centroid qua nhiều frame, ước lượng sai số và hiển thị quỹ đạo ứng viên. Tách rõ ảnh thử nghiệm với kiểm định WCS/PSF/noise để tránh nhầm sai số căn chỉnh thành chuyển động.
3. **Đường cong sáng cho RW Aurigae và R Draconis**: đo thông lượng nhất quán theo aperture/PSF qua epoch và hiển thị sai số; cần xử lý blending, chất lượng frame và hiệu chuẩn trước khi đưa ra kết luận về biến quang.
4. **So sánh đa detector/phổ**: xây dựng cube hoặc phổ theo nguồn, kèm bandpass, thời gian và cờ chất lượng; không chỉ đổi detector rồi ghép pixel có đáp ứng khác nhau.
5. **Overlay Gaia/WISE tổng quát**: cross-match theo tọa độ và epoch, hiện nguồn tham chiếu cùng sai số và nguồn dữ liệu.

## Giới hạn chưa được chứng minh

Coverage đã đo cho năm mục tiêu ở một detector và FoV cụ thể; chưa kiểm tra mọi detector, FoV hay khoảng ngày. WISE cần DR1 còn bốn mục tiêu có coverage QR3 trong truy vấn này. Tại lúc viết, frame API của release mới đang chờ xác minh sau sửa. Mã đặt frame lên lưới WCS TAN chung nhưng không đồng nghĩa với đăng ký astrometry theo sao nền; chưa lập quỹ đạo. Trình phát hỗ trợ duyệt và so ảnh bằng mắt; mọi phát hiện cần phân tích thiên văn độc lập.

## Nguồn chính

- [Challenge chính thức: Planet X and SPHEREx](https://www.spaceappschallenge.org/2026/challenges/planet-x-and-spherex/)
- [IRSA SPHEREx Data Access](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-access/)
- [IRSA SPHEREx mission/archive tools](https://irsa.ipac.caltech.edu/Missions/spherex.html)
- [IRSA SPHEREx Data Products](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-products/)
- [IRSA SPHEREx flag definitions](https://irsa.ipac.caltech.edu/onlinehelp/spherex/spherex/sp.html)
- [IRSA SPHEREx Mosaic tutorial](https://caltech-ipac.github.io/irsa-tutorials/spherex-mosaic/)
