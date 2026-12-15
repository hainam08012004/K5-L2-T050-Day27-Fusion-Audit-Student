# Báo cáo cá nhân — DangThiVanLy-2A202603315

## 1. Thông tin thành viên

- Họ tên: Dang Thi Van Ly
- MSSV: 2A202603315
- Email: Dang-Van-Ly@users.noreply.github.com
- Bí danh & vai trò trong nhóm: P6 — Chuyên viên kiểm chứng hình ảnh & Xưởng CVAT (kiểm tra T1 `seq01 f0`, đối chiếu ảnh `seq01`/`seq04`, thực hiện `ket-qua/cvat_features.md` và `ket-qua/tinh-nang/fusion_doctor.py`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Ủng hộ giữ `no_support_frames: 3` với `min_points: 10`, vì toàn bộ `40/41` track thật ở `seq 01–04` (và `10/10` track ở `seq 05`) luôn có `332–735` điểm LiDAR/frame, duy nhất box ma `seq04 T90` rơi về `0` điểm suốt `8` frame (`4–11`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_04 / frame 6 / track 90 / cam01 & cam05` (`no_support`, `< 10 pts`) — **Đúng**, vì trên cả `cam01` lẫn `cam05` vị trí cuboid `T90` là mặt đường trống hoàn toàn, không có xe thật, không có detection 2D và `0` điểm LiDAR.
- Một lần đổi ý khi thấy số liệu mới: Khi chỉ xem `track_health_01.csv` theo track, `median_residual_px` của các track trên `sequence_01` chỉ `2.0–4.6 px` (do bị trung vị 3 camera che lấp); chỉ khi tách bảng theo `frame × cam` trong `Fusion Doctor` mới thấy `cam03` vọt đỏ `17.9–20.3 px` từ đúng `frame 8`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Chuyển từ `frame 7` (`0.8 px`) sang `frame 8` (`15.8 px`) trên cùng xe đỗ `T2` của `seq01 cam03`: xe không di chuyển mà hộp cuboid vẫn nhảy vọt gần `16 px` cùng hướng với xe chạy `T8` (`11.8 px`) — chữ ký chắc chắn của lỗi calibration.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): Phụ trách 6 lượt kiểm chứng hình ảnh (`seq01` `f7/f8 T2`, `f10 T8`; `seq04` `f5 T5`, `f6 T90` trên `cam01` & `cam05`) ghi trong `audit_log.csv`, toàn bộ `ket-qua/cvat_features.md` và script `ket-qua/tinh-nang/fusion_doctor.py` xuất `fusion_doctor_report.html`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian** giữa camera và LiDAR/nhãn (`Δt ≠ 0`). Mã nguyên nhân gốc là **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ tính độc lập của tập hold-out `sequence_05`, tránh tinh chỉnh ngưỡng sau khi thấy kết quả hold-out làm sai lệch đánh giá năng lực tổng quát của bộ kiểm tra.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân là **tráo ID giữa hai xe** hoặc **nhảy tọa độ hộp 3D ở một frame**. Dùng 1 lượt mở ảnh tại frame chuyển tiếp: nếu cuboid mang ID đó ôm gọn vào một thân xe khác ở vị trí mới thì là tráo ID; nếu cuboid nhảy vào vùng không có xe hoặc lệch hẳn khỏi thân xe thì là lỗi vị trí gán nhãn.
