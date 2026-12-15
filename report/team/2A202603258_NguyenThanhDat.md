# Báo cáo cá nhân — DoNgocKhanhLinh-2A20260105

## 1. Thông tin thành viên

- Họ tên: Do Ngoc Khanh Linh
- MSSV: 2A20260105
- Email: linh.dnk260105@example.edu.vn
- Bí danh & vai trò trong nhóm: P5 — Trưởng QC & Kiểm chứng Hold-out (kiểm ảnh `seq03 cam05` và `seq05 cam01`, lập `ket-qua/qc6.csv` và `ket-qua/decision.md` cho cả 5 sequence)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Phối hợp kiểm chứng ngưỡng lô `calib_deg: 0.5` (`~8.7 px` tại `fx = 1000 px`) làm ranh giới Rework cảm biến trong `qc6.csv`: `seq01 cam03` đạt `1.10°` (`18.9–20.4 px`) và `seq05 cam01` đạt `0.75°` (`12.4–14.6 px`), đều vượt rõ ranh giới `0.5°`.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_05 / frame 11–12 / track 5 & track 7 / cam01` (`calib_step = 0.75 deg`) — **Đúng**, vì tại `frame 11` xe đỗ `T5` khớp sát (`0.5 px`), sang `frame 12` `T5` dịch sang trái `11.8 px` dù đứng yên, còn xe chạy `T7` cũng dịch sang trái `10.9 px` (cùng `seq03 cam05` `T10 = 79.8 px`).
- Một lần đổi ý khi thấy số liệu mới: Ban đầu tôi định gán `Rework cả sequence` cho các chuỗi có lỗi (`seq01`, `seq03`, `seq05`); sau khi đối chiếu từng camera và từng track, tôi thu hẹp quyết định về **đơn vị nhỏ nhất đúng** (chỉ Rework `cam03 f8–19` + `T3` ở `seq01`, `cam05` + `T2/T4/T6` ở `seq03`, và `cam01 f12–19` + `T3↔T8` ở `seq05`, giữ xác nhận sạch cho các camera còn lại).
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Kiểm chứng đối chiếu cùng một frame trên camera bị cờ: tại `seq05 f12 cam01`, xe đỗ `T5` (`11.8 px`) và xe chạy `T7` (`10.9 px`) lệch như nhau ⇒ calibration; còn tại `seq03 f2 cam05`, xe đỗ `T1` không trượt trong khi xe chạy `T10` tụt `79.8 px` ⇒ đồng bộ (`Δt ≈ +200 ms`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): Phụ trách toàn bộ `15` dòng `seq01–05 × 3 cam` trong `ket-qua/qc6.csv`, toàn bộ `ket-qua/decision.md`, và trực tiếp kiểm `6` lượt ảnh (`3` lượt `seq03 cam05` + `3` lượt `seq05 cam01`) ghi trong `audit_log.csv`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi khả năng cao là **lệch đồng bộ thời gian** giữa luồng ảnh camera và luồng LiDAR/nhãn. Mã nguyên nhân gốc là **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để bảo đảm tính khách quan của đánh giá hold-out, tránh nhìn lỗi trên `sequence_05` rồi quay lại nới/siết ngưỡng theo cảm tính.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân gồm (1) **tráo ID giữa hai xe** ở 2 frame liên tiếp và (2) **gán sai vị trí cuboid** khiến box nhảy bất thường ở 1 frame. Mở 1 lượt ảnh tại frame nhảy: nếu ID đó nằm khớp trên một xe thật ở vị trí khác thì là tráo ID; nếu cuboid nằm trệch ra vùng trống không có xe thì là lỗi vị trí box.
