# Báo cáo cá nhân — HoangGiaBao-2A202603138

## 1. Thông tin thành viên

- Họ tên: Hoàng Gia Bảo
- MSSV: 2A202603138
- Email: baohoanggia9@gmail.com
- Bí danh & vai trò trong nhóm: P3 — Người chạy lệnh & Kỹ thuật Python (chạy `labkit`, `fusion_checks_l2.py`, viết luật Nhánh B, chạy CUSUM & hồi quy Nhánh C)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đề xuất thêm 2 ngưỡng Nhánh B trong `thresholds.yaml`: `iou_min_2d_3d: 0.5` (camera sạch giữ `IoU > 0.7`, các đoạn lệch calib/sync tụt xuống `0.12–0.44`) và `ground_tol_m: 0.3` (41/41 track trong 4 sequence có đáy `z - h/2 ∈ [-1.90, -1.71] m`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_02 / frame 10 / track 2 & track 7 / cam03` (2 lượt kiểm chéo trên sequence 0 cờ) — **Sạch đúng thực tế**, vì cả xe đỗ `T2` (`1.4 px`, `371` điểm LiDAR) lẫn xe chạy `T7` (`0.6 px`, `541` điểm LiDAR) đều khớp sát thân xe trên ảnh và box 2D.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu tôi thấy `sequence_03` có luật `moving_only` chỉ báo `cam05` từ `frame 0–9` nên nghĩ lỗi đồng bộ kết thúc ở frame 9; nhưng khi chạy thêm luật `iou_2d_3d` và xem sai số từng track trên `cam05`, tôi thấy `T8` vẫn lệch tới `89.5 px` ở `frame 13` (`IoU = 0.13` đoạn `12–15`), nên xác định `cam05` lệch đồng bộ xuyên suốt `frame 0–19`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Hệ số góc `a` và hệ số chặn `b` của hồi quy `residual_px = a × speed + b`: `seq01 cam03` có `a = -0.127`, `b = 13.21 px` (calibration), trong khi `seq03 cam05` có `a = +1.981 px/(m/s)`, `b = 1.28 px` (đồng bộ).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): Phụ trách mã mở rộng trong `scripts/fusion_checks_l2.py` (`iou_2d_3d`, `ground_contact`), xuất `ket-qua/track_health_01..04.csv`, `ket-qua/flags_01..04.csv` (cập nhật `checked=yes`, `correct=yes`), chạy đúng 1 lần `sequence_05` sau tag `lock-d27` ra `ket-qua/flags_holdout.csv` (`3/3` `checked=yes`, `correct=yes`), và ghi 2 lượt kiểm chéo `sequence_02` trong `ket-qua/audit_log.csv`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là **lệch đồng bộ thời gian (`time-sync offset`)** giữa ảnh camera và dữ liệu LiDAR/cuboid. Mã nguyên nhân gốc hợp lệ là **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để ngăn việc tinh chỉnh ngưỡng ăn khớp ngược theo kết quả của `sequence_05` (overfitting/leakage), bảo đảm đánh giá khách quan hiệu năng thực tế của bộ auto-QC trên dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể: (1) **tráo track ID** với một xe khác ở khoảng cách xa giữa 2 frame liên tiếp, hoặc (2) **nhảy tọa độ hộp 3D** do gán nhãn/tracking lỗi trên 1 frame. Mở ảnh tại frame xảy ra bước nhảy: đối chiếu xem ID đó có vừa nhảy sang nằm đúng lên thân một chiếc xe khác hay nằm sai hoàn toàn khỏi mọi xe.
