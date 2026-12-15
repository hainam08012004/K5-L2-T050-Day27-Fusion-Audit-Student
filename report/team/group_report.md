# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: T050 (`K5-L2-T050-Day27-Fusion-Audit-Student`)
- Nhánh thực hiện: C (kết hợp 2 luật Nhánh B `iou_2d_3d` và `ground_contact`, cộng phân tích CUSUM, hồi quy theo tốc độ và recall có mẫu số)
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md) (6 thành viên: 1 Trưởng nhóm `P1` và 5 Thành viên `P2`–`P6`)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml` (`calib_deg: 0.5` giữ nguyên; toàn bộ 6 ngưỡng bắt buộc + 2 ngưỡng Nhánh B đều gắn `# lý do:` từ phân bố 41 track trong `ket-qua/track_health_01..04.csv`).
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`:
  - Tổng hợp 8 luật trên `sequence_01..04`: phát hiện `12` cờ, đã kiểm chứng `12/12` cờ đúng (`0` cờ sai); `sequence_02` sạch (`0` cờ).
  - Tách lỗi cảm biến: `sequence_01 cam03` lệch **calibration (`SNS`)** từ `frame 8` (xe đỗ `18.9 px` ≈ xe chạy `20.4 px`, hồi quy `a = -0.127 px/(m/s)`, CUSUM cắt ngưỡng ở `frame 8`); `sequence_03 cam05` lệch **đồng bộ thời gian (`SNS` / `PRC`)** (xe đỗ `2.08 px` khớp, xe chạy `9.59 px`, `moving - static = 9.7 px` ở f0–9, hồi quy `a = +1.981 px/(m/s)`, ước lượng trễ `+200 ms`).
  - Recall ước lượng (Nhánh C): `7/7` lỗi thực tế trên `sequence_01..04` và `2/2` lỗi độc lập trên `sequence_05`.
- Quỹ lượt mở ảnh đã dùng: **`26 / 30`** lượt (`sequence_01`: 6, `sequence_02`: 2, `sequence_03`: 8, `sequence_04`: 3, `sequence_05`: 7; tối đa 2 lượt/track; chi tiết trong `ket-qua/audit_log.csv`).

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27` (chạy đúng 1 lần, không chỉnh ngưỡng):

- **`calib_step` trên `cam01` đoạn `frame 12–19` (`0.75 deg`, ~`12.4–14.6 px`):** Kiểm chứng trực quan tại `frame 11 → 12` cho thấy xe đỗ `T5` nhảy từ `0.5 px` lên `11.8 px`, xe chạy `T7` lệch `10.9 px` cùng chiều — xác nhận **lỗi calibration (`SNS`, `1/1` đúng)**. CUSUM cắt ngưỡng ở `frame 13`, hồi quy `a = -0.197 px/(m/s)`.
- **`implied_speed` trên `track 3` (`95 m/s`) và `track 8` (`91 m/s`) đoạn `frame 14–15`:** Kiểm chứng trên `cam05` tại `frame 14 → 15` xác nhận `T3` (xe đỗ bên phải `(18.9, -6.1)`) và `T8` (xe chạy làn trái `(14.3, 1.8)`) bị **tráo track ID (`LBL`, `2/2` đúng)**.
- **`cam03` (`2.29–2.62 px`) và `cam05` (`2.09–2.18 px`):** Sạch về cảm biến, `0` cờ sai. Tổng cộng hold-out đạt **`3/3` cờ đúng**.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

- **`sequence_01`**: **Rework** `cam03` từ `frame 8–19` (`SNS` — hiệu chuẩn lại góc xoay `+0.90°–1.10°` về `< 0.5°`); **Rework** `track 3` đoạn `frame 10–19` (`LBL` — sửa chiều dài `5.44 m` về `~4.35 m`); `cam01` và `cam05` sạch sau khi sửa `track 3`.
- **`sequence_02`**: **Release** toàn bộ `cam01`, `cam03`, `cam05` (`0` cờ, xe đỗ `1.60–2.07 px`, xe chạy `2.31–3.06 px`).
- **`sequence_03`**: **Rework** `cam05` đoạn `frame 0–19` (`SNS`/`PRC` — đồng bộ lại độ trễ `~200 ms`); **Rework** `track 2` `frame 6–9` (`LBL` — sửa lật yaw `180°`) và `track 4 ↔ track 6` `frame 11–12` (`LBL` — sửa tráo ID `84.4 m/s`); `cam01` và `cam03` sạch về cảm biến.
- **`sequence_04`**: **Rework** `track 5` (`LBL` — chỉnh chiều dài `9.50 m` về `~4.5 m`) và `track 90` `frame 4–11` (`MDL`/`LBL` — xóa box ma `0` điểm LiDAR); cả 3 camera sạch về cảm biến.
- **`sequence_05` (hold-out)**: **Rework** `cam01` từ `frame 12–19` (`SNS` — hiệu chuẩn lại về `< 0.5°`) và **Rework** `track 3 ↔ track 8` từ `frame 14–15` (`LBL` — gán lại đúng ID liên tục); `cam03` và `cam05` sạch về cảm biến.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md` (đủ 6 thành viên của nhóm `T050`).
- Phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã chạy được trong `ket-qua/tinh-nang/fusion_doctor.py` (xuất `ket-qua/tinh-nang/fusion_doctor_report.html`, giảm số frame phải rà soát từ `80/80` xuống `17/80` frame trọng tâm và ước lượng góc/độ trễ không tốn thêm lượt mở ảnh).
