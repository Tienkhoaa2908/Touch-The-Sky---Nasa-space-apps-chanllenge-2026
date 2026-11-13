# Đối chiếu đề Planet X and SPHEREx với bản sandbox

> Cập nhật: 13/11/2026. Đối chiếu trang challenge chính thức, hướng dẫn archive IRSA hiện hành và mã nguồn trong repo.

## Câu trả lời ngắn: đề yêu cầu chuỗi thời gian

Đề yêu cầu người dùng nhập RA/Dec rồi xem **nhiều ảnh của cùng một vùng trời theo các thời điểm khác nhau, như một video**, để dễ nhận ra vật thể thay đổi vị trí. Đây là chuỗi thời gian; đề không yêu cầu ghép nhiều ô trời thành ảnh mosaic không gian. Mosaic của SPHEREx là sản phẩm khác, thường ghép theo trục bước sóng thành khối dữ liệu 102 lớp. Vì thế so sánh A/B là hạt nhân tốt để kiểm tra hai epoch, nhưng một cặp không thay thế được trình phát cả chuỗi.

## Bảng đối chiếu

| Yêu cầu | Repo trước sandbox | Trạng thái trong sandbox | Còn cần làm |
| --- | --- | --- | --- |
| Công cụ web công khai để xem ảnh SPHEREx | Có giao diện web, truy vấn IRSA và cutout ảnh thật | Có | Sau deploy cần kiểm tra công khai và API ở project mới |
| Nhập RA/Dec cho vùng trời | Có, nhận độ thập phân hoặc tọa độ giờ/phút/giây | Có | Kiểm tra lại năm mục tiêu mẫu với release hiện hành |
| Chuỗi nhiều epoch như video | Chỉ có duyệt từng ảnh, giữ A/B và nhấp nháy hai ảnh | Đã thêm phát chuỗi theo thời gian, tốc độ chậm/vừa/nhanh, tự tải từng frame và lặp chuỗi | Cần chạy thử live trên các mục tiêu có độ phủ đủ dày; chưa làm đăng ký sao hoặc fit chuyển động |
| Thử trên Barnard’s Star, Epsilon Indi B, WISE 0855, RW Aurigae, R Draconis | Có preset tọa độ cho cả năm | Có | Preset tọa độ chưa chứng minh archive có đủ ảnh ở release/detector đã chọn; bổ sung bảng tình trạng độ phủ và bộ mẫu có dữ liệu thật |
| Cập nhật được khi archive có release mới | Có chọn release nhưng mặc định QR2 | Mặc định QR3, thêm DR1; API tạo collection theo release | Bổ sung kiểm tra định kỳ release/metadata; không hard-code giả định năm dữ liệu |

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

Tại checkpoint này, chưa có bằng chứng rằng cả năm mục tiêu đều có đủ frame DR1/QR3 để phát chuỗi hữu ích. Mã đặt frame lên lưới WCS TAN chung nhưng chưa fit hiệu chỉnh astrometry giữa ảnh, chưa đồng bộ PSF/background giữa release/epoch và chưa lập quỹ đạo. Trình phát là công cụ duyệt dữ liệu và phát hiện bằng mắt; mọi phát hiện cần phân tích thiên văn độc lập.

## Nguồn chính

- [Challenge chính thức: Planet X and SPHEREx](https://www.spaceappschallenge.org/2026/challenges/planet-x-and-spherex/)
- [IRSA SPHEREx Data Access](https://irsa.ipac.caltech.edu/spherex-archive-documentation/spherex-data-access/)
- [IRSA SPHEREx mission/archive tools](https://irsa.ipac.caltech.edu/Missions/spherex.html)
- [IRSA SPHEREx Mosaic tutorial](https://caltech-ipac.github.io/irsa-tutorials/spherex-mosaic/)
