# Lộ trình đề xuất

Các mục dưới đây ghi trạng thái repo sandbox tại 14/11/2026. Luồng challenge đã triển khai được đánh dấu hoàn tất; các mục nghiên cứu chưa có bằng chứng vẫn để mở.

## Lát cắt kỹ thuật hiện tại

- [x] Tải cutout WISE 0855 thật, kiểm tra bước sóng và chọn 3 cặp.
- [x] Căn chỉnh, PSF cross-convolution, export ảnh sai khác và provenance.
- [x] Demo web trước/sau, highlight, evidence và nhận xét cục bộ.
- [x] Cộng ảnh trong epoch theo phổ và đo centroid độc lập kèm sai số có điều kiện.
- [x] Truyền covariance nội suy cho S/N; đối chứng sao giữ lại, bootstrap và injection nền thật.
- [x] Mở rộng trường sao tham chiếu, đối chiếu Gaia và kiểm tra đổi tập sao căn chỉnh.
- [x] Bỏ lần lượt 14 sao, thử affine và 32 injection mỗi cấu hình; giữ cả giới hạn nền ảnh.
- [x] Thử fit nhiều nguồn IR/ePSF trên 30 vùng khóa trước; chưa đạt gate thay mặc định.
- [x] Tải 129 cutout ở ba trường mới và kiểm tra Gaia/nguồn giả theo protocol khóa trước; giữ cả trường không đủ sao căn chỉnh.
- [x] Thêm quality gate, IR deblend/Huber và kiểm tra khóa trước trên 115 cutout ở ba trường khác; chưa qua gate thay mặc định.
- [x] Tách calibration/validation, khóa error floor trước khi thử 122 cutout/3 trường mới; chưa đạt gate vị trí/covariance.
- [x] Ablation 2×2 trên 5 trường đã mở; giữ baseline đơn giản, khóa covariance theo S/N/nền trước 135 cutout/3 trường mới; chưa qua gate tổng.
- [ ] Chẩn đoán bias/nguồn chồng ở vùng w350, thêm đặc trưng quan sát và calibration đa dạng theo trường trước một tập ngoài mới.
- [ ] Kiểm tra đáp ứng phổ đầy đủ, injection nhiều vị trí và thêm epoch thứ ba.
- [ ] Xác minh chuyển động của WISE 0855 bằng dữ liệu này.

Xem [benchmark ngoài trường](EXTERNAL_BENCHMARK.md), [kết quả Gaia](WISE0855_GAIA.md), cùng [research và tài liệu](GAIA_RESEARCH.md).

## Chuẩn bị

- [x] Đọc Details và kiểm tra Resources của đề chính thức.
- [x] Tạo repo GitHub public và tài liệu khởi đầu.
- [ ] Kiểm tra lại Resources khi công bố ngày 13/11/2026.
- [ ] Thống nhất vai trò thành viên, phạm vi demo và giấy phép mã nguồn.

## Khi bắt đầu triển khai

### 1. Xác minh dữ liệu trước

- [x] Ghi nguồn, phiên bản, cách truy vấn, hash và giới hạn dữ liệu.
- [x] Truy vấn quan sát có thời điểm khác nhau; coverage 5 mục tiêu đã ghi trong [audit challenge](CHALLENGE_GAP_AUDIT.md).
- [x] Kiểm tra hệ tọa độ, epoch, đơn vị, WCS và cờ chất lượng trong luồng frame.
- [x] Lập manifest có nguồn gốc và hash cho bộ mẫu ngoại tuyến.

### 2. Hoàn thiện luồng nhỏ đầu tiên

- [x] Chốt công nghệ theo luồng lấy và xử lý dữ liệu.
- [x] Nhập và kiểm tra RA/Dec, chọn vùng trời, release và khoảng thời gian.
- [x] Tạo cutout cùng vùng phủ, đặt lên lưới tọa độ chung.
- [x] Hiển thị chuỗi ảnh theo thời gian với play/pause, bước frame và thời điểm quan sát.
- [x] Xử lý trạng thái tải, lỗi, dữ liệu trống và fallback QR3 → DR1 khi không có coverage.

### 3. Kiểm chứng và đóng gói demo

- [x] Truy vấn đủ 5 mục tiêu trong `CHALLENGE.md`; ghi coverage và giới hạn theo release.
- [ ] Kiểm tra hiển thị trên màn hình nhỏ và thao tác bàn phím.
- [x] Ghi quy trình tái tạo, cấu hình, lệnh chạy và kiểm thử phù hợp.
- [ ] Chuẩn bị demo, thuyết minh và ghi nguồn dữ liệu/tài sản.

### Sau luồng chính, tùy thời gian

- [ ] Chọn trường nhìn và tạo URL chia sẻ tọa độ.
- [ ] So sánh, cộng/trừ ảnh với giải thích phương pháp chuẩn hóa.
- [ ] Chọn dải phổ/nhóm detector và hiển thị metadata chất lượng.
- [ ] Overlay catalog hoặc tạo phổ khi dữ liệu và thời gian cho phép.
