# Báo cáo cá nhân — NguyenHaiNam-2A202603309

## 1. Thông tin thành viên

- Họ tên: Nguyen Hai Nam
- MSSV: 2A202603309
- Email: hainam08012004@users.noreply.github.com
- Bí danh & vai trò trong nhóm: P1 — Trưởng nhóm & Điều phối (giữ nhịp 180 phút, cập nhật tập trung `TEAM.md` tránh xung đột Git, khóa `lock-d27`, merge nhánh, tổng hợp `group_report.md`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Phối hợp cùng P2 chốt `calib_deg: 0.5` (tiêu chí lô tương đương `8.7 px` tại `fx = 1000 px`) và `calib_min_frames: 3` để tránh bắt nhiễu đơn lẻ 1 frame trên `sequence_02` (độ lệch tối đa theo frame chỉ `~4.1 px`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_01 / frame 15 / track 7 / cam03` (`iou_2d_3d`, `IoU = 0.44`) — **Đúng**, vì hình chiếu cuboid xe chạy `T7` lệch sang phải thân xe `22.7 px` (cùng chiều và biên độ với xe đỗ `T2` lệch `15.8 px` ở `frame 8`), chứng tỏ lệch calibration từ `frame 8`.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu khi thấy `T7 & T9` (`sequence_02`) và `T8 & T10` (`sequence_04`) có tâm gần nhau (`0.07–1.28 m`) tôi định thêm luật chồng lấn BEV; nhưng khi kiểm tra chuỗi tọa độ trên `sequence_02` thấy đây là xe hai làn chạy giao nhau trong dữ liệu sạch nên tôi dừng luật đó để không tạo cờ giả, giữ `iou_2d_3d` và `ground_contact`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh cặp **xe đỗ vs xe chạy** trên cùng camera và hệ số dốc `a` trong hồi quy `px = a × speed + b` (`seq01 cam03`: `a = -0.127` và `seq05 cam01`: `a = -0.197` là calibration; `seq03 cam05`: `a = +1.981` là đồng bộ).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): Quản lý tập trung `TEAM.md`, tổng hợp `report/team/group_report.md`, khóa tag `lock-d27` và xác nhận 2 lượt `sequence_01` (`f15 T7`, `f17 T9` trên `cam03`) trong `ket-qua/audit_log.csv`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nằm ở **đồng bộ thời gian (time-sync)** giữa camera và LiDAR/nhãn, vì vật đứng yên không thay đổi vị trí khi lệch `Δt` nên vẫn khớp, còn xe chạy đã dịch chuyển thêm `v × Δt` khiến cuboid trượt khỏi thân xe. Mã nguyên nhân gốc là **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: `sequence_05` là tập kiểm chứng độc lập (hold-out) để đo khả năng tổng quát hóa của bộ ngưỡng đã chọn. Nếu xem kết quả `sequence_05` rồi mới sửa ngưỡng thì sẽ bị rò dữ liệu (data leakage), làm mất tính khách quan của đánh giá.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân gồm (a) **tráo ID (ID swap)** giữa hai track khác nhau giữa hai frame liền kề, hoặc (b) **nhảy/lỗi tọa độ cuboid** ở một frame. Dùng 1 lượt mở ảnh tại frame vừa nhảy: nếu ID đang kiểm tra nhảy sang ôm vừa một xe khác ở làn/vị trí khác (như `T3 ↔ T8` ở `seq05 f15`) thì là tráo ID; nếu cuboid văng ra chỗ trống không ôm xe nào thì là lỗi vị trí box.
