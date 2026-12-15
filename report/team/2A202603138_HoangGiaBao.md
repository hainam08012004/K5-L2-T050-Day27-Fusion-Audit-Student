# Báo cáo cá nhân — HoangGiaBao-2A202603138

## 1. Thông tin thành viên

- Họ tên: Hoang Gia Bao
- MSSV: 2A202603138
- Email: 26ai.baohg@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P4 — Trưởng nhật ký (người duy nhất ghi `ket-qua/audit_log.csv`, giữ quỹ `26/30` lượt mở ảnh, kiểm ảnh `seq03`, viết `ket-qua/check_report.md`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đề xuất giữ `v_max_car_ms: 50` (thay vì đặt thấp sát vận tốc tối đa bình thường `14.07 m/s`), giúp bắt gọn cả 2 vụ tráo ID (`84.4 m/s` ở `seq03` và `95 / 91 m/s` ở `seq05`) mà không báo giả trên xe chạy nhanh bình thường.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_03 / frame 11–12 / track 4 & track 6 / cam01` (`implied_speed = 84 m/s`) — **Đúng**, vì tại `frame 11` `T4` ở vị trí gần (`x = 23.0 m`) và `T6` ở vị trí xa (`x = 31.5 m`), nhưng sang `frame 12` `T4` nhảy lên `x = 31.5 m` còn `T6` nhảy về `x = 23.0 m`.
- Một lần đổi ý khi thấy số liệu mới: Trước khi kiểm tra `sequence_03`, tôi dự định chia đều 30 lượt cho 4 sequence (~7–8 lượt/seq); nhưng vì `sequence_02` sạch (`0` cờ) nên tôi chỉ dùng `2` lượt kiểm chéo ở `seq02`, tiết kiệm được **`11` lượt dự phòng** cho hold-out `sequence_05` (cuối cùng dùng `7` lượt ở `seq05`, tổng cộng `26/30` lượt).
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Bảng đối chiếu trung vị `parked_med` vs `moving_med`: `seq01 cam03` (`18.9` vs `20.4 px`) và `seq05 cam01` (`11.8` vs `10.9 px` tại f12) lệch đồng loạt cả hai nhóm; trong khi `seq03 cam05` chỉ lệch xe chạy (`9.59 px` vs xe đỗ `2.08 px`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): Trực tiếp ghi và kiểm soát toàn bộ `26` dòng trong `ket-qua/audit_log.csv` (gồm 5 lượt tự kiểm `seq03` `T2`, `T4`, `T6`), hoàn thiện toàn bộ `ket-qua/check_report.md` (precision `12/12` + `3/3`, bảng 15 cặp đỗ/chạy, CUSUM, hồi quy và recall).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi khả năng cao nằm ở **đồng bộ thời gian** giữa camera và LiDAR/nhãn (xe đỗ đứng yên nên không lệch khi trễ `Δt`, chỉ xe chạy lệch tỷ lệ với vận tốc). Mã nguyên nhân là **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Vì `sequence_05` là tập hold-out; khóa ngưỡng tại `lock-d27` trước khi mở `sequence_05` bảo đảm kết quả kiểm tra không bị thiên lệch do sửa ngưỡng chạy theo đáp án hold-out.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân gồm **tráo ID giữa hai xe** hoặc **nhảy tọa độ cuboid đơn frame**. Mở 1 lượt ảnh tại frame bị nhảy: nếu ID đang kiểm tra xuất hiện gọn trên một xe khác ở vị trí mới thì là tráo ID; nếu cuboid văng ra khoảng trống không khớp xe nào thì là lỗi vị trí box.
