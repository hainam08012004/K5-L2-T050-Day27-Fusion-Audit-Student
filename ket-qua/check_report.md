# Bảng đúng/sai của bộ kiểm tra · Day 27

*(Lưu ý kiểm chứng: sử dụng `26/30` lượt mở ảnh — `seq01`: 6, `seq02`: 2, `seq03`: 8, `seq04`: 3, `seq05`: 7; tối đa 2 lượt/track — đối chiếu trực tiếp qua phép chiếu cuboid `day27_geometry.py` khớp CVAT ≥ 2.84 trên ảnh camera và point cloud LiDAR.)*

## 1. Kết quả trên 4 sequence thực hành (`sequence_01`–`04`, trước `lock-d27`)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | `cam03` frame 8–19 (`1.10 deg`, ~19.2 px); đối chiếu trước/sau f7→f8 trên T2 |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | `cam05` frame 0–9 (`moving - parked = 9.7 px`, T10 lệch `79.8 px` tại f2) |
| size_plausible | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | `T5` frame 0–19 (`l=9.50 m` vượt ngưỡng `[3.0, 6.0] m`, lệch tâm `8.3 px`) |
| size_drift | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | `T3` frame 10–19 (`l` tăng `4.35 → 5.44 m`, `size_cv=0.1111`) |
| yaw_flip | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | `T2` frame 6–9 (hướng nhảy `180.0 deg`: `0 deg` thay vì `-180 deg`) |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | `T4` và `T6` frame 11–12 (`84 m/s`, xác nhận tráo ID trên `cam01`) |
| no_support | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | `T90` frame 4–11 (`0` điểm LiDAR, đối chiếu `cam01` + `cam05` không có xe) |
| iou_2d_3d *(Nhánh B)* | sequence_01, sequence_03 | 4 | 4 | 4 | 0 | 4/4 | `seq01 cam03` T7 (`0.44`), T9 (`0.34`); `seq03 cam05` T8 (`0.13` f12–15), T10 (`0.12` f2–4) |
| ground_contact *(Nhánh B)* | — | 0 | 0 | 0 | 0 | 0/0 | Tất cả 41 track có đáy `z - h/2 ∈ [-1.90, -1.71] m` quanh `z = -1.8 m` |

**Tổng hợp `sequence_01..04`:** `12/12` cờ đúng (`0` cờ sai).

## 2. Kết quả trên sequence kiểm tra Hold-out (`sequence_05`, chạy 1 lần sau `lock-d27`)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_05 | 1 | 1 | 1 | 0 | 1/1 | `cam01` frame 12–19 (`0.75 deg`, ~12.6–14.6 px); xe đỗ `T5` dịch `11.8 px` & xe chạy `T7` dịch `10.9 px` ở f12 |
| implied_speed | sequence_05 | 2 | 2 | 2 | 0 | 2/2 | `T3` (`95 m/s`) và `T8` (`91 m/s`) frame 14–15: tráo ID giữa xe đỗ `T3` (`(18.9,-6.1)`) và xe chạy `T8` (`(14.3,1.8)`) |

**Tổng hợp Hold-out (`sequence_05`):** `3/3` cờ đúng (`0` cờ sai); tổng toàn bài 5 sequence đạt **`15/15` cờ đúng**.

## 3. Sequence sạch (`sequence_02`) và độ nhạy ngưỡng

- `sequence_02` cho **0 cờ** trên cả 8 luật (`calib_step`, `moving_only`, `size_plausible`, `size_drift`/`yaw_flip`, `implied_speed`, `no_support`, `iou_2d_3d`, `ground_contact`).
- Toàn bộ 10 track của `sequence_02` có `size_cv = 0.0000`, `max_yaw_jump_deg = 0.0°`, vận tốc từng bước tối đa `13.63 m/s`, số điểm LiDAR `336–618` điểm/frame, độ lệch trung vị theo camera `1.60–2.07 px` (xe đỗ) và `2.31–3.06 px` (xe chạy).
- Phép thử độ nhạy: nếu hạ `moving_px` xuống `2.0 px` hoặc `calib_deg` xuống `0.2°`, nhiễu mô phỏng bình thường trên `sequence_02` (`diff = +1.46 px` ở `cam03`, tối đa đơn frame `~3.5 px`) sẽ sinh cờ giả. Việc giữ bộ ngưỡng khóa tại `lock-d27` giúp bắt trọn cả `3/3` lỗi trên `sequence_05` mà không tạo cờ giả ở `cam03`/`cam05` của `sequence_05`.

## 4. Phân biệt đồng bộ và calibration (Nhánh B — bảng độ lệch trung vị theo camera)

Phân biệt đồng bộ và calibration:
- Tại `sequence_01 cam03` frame 8–19: xe đỗ **T2** lệch `15.8 px` ở frame 8 (f7: `0.8 px`), xe đỗ `cam03` f8–19 lệch trung vị `18.9 px`; xe chạy **T8** (`11.8 px`), **T7** (`22.7 px`), **T9** (`18.6 px`), nhóm xe chạy lệch `20.4 px` ⇒ **lỗi calibration (`SNS`)**.
- Tại `sequence_05 cam01` frame 12–19 (hold-out): xe đỗ **T5** nhảy từ `0.5 px` (f11) lên `11.8 px` (f12), xe chạy **T7** cũng lệch `10.9 px` (f12), trung vị f12–19 đạt `12.4–14.6 px` (`0.75°`) ⇒ **lỗi calibration (`SNS`)**.
- Tại `sequence_03 cam05`: xe đỗ **T1–T6** giữ trung vị `2.08 px`; xe chạy **T10** lệch `79.8 px` (f2) và **T8** lệch `89.5 px` (f13), nhóm xe chạy trung vị `9.59 px` (`moving - parked = 9.7 px` ở f0–9) ⇒ **lỗi đồng bộ thời gian (`SNS` / `PRC`)**.

| Sequence | Camera | Trung vị xe đỗ (px) | Trung vị xe chạy (px) | Chênh lệch (chạy − đỗ) | Kết luận |
| --- | --- | ---: | ---: | ---: | --- |
| sequence_01 | cam01 | 2.41 | 2.01 | −0.40 | Sạch |
| sequence_01 | cam03 | 15.84 *(f8–19: 18.9)* | 13.28 *(f8–19: 20.4)* | −2.57 *(f8–19: +1.5)* | **Lệch calibration (`calib_step` từ f8)** |
| sequence_01 | cam05 | 2.44 | 2.15 | −0.29 | Sạch |
| sequence_02 | cam01 | 1.70 | 2.31 | +0.61 | Sạch |
| sequence_02 | cam03 | 1.60 | 3.06 | +1.46 | Sạch |
| sequence_02 | cam05 | 2.07 | 2.50 | +0.43 | Sạch |
| sequence_03 | cam01 | 2.19 | 1.71 | −0.48 | Sạch |
| sequence_03 | cam03 | 2.05 | 2.23 | +0.17 | Sạch |
| sequence_03 | cam05 | 2.08 | 9.59 | **+7.51** | **Lệch đồng bộ (`moving_only`)** |
| sequence_04 | cam01 | 2.58 | 2.09 | −0.50 | Sạch *(trừ box `T5` quá dài `l=9.50m`)* |
| sequence_04 | cam03 | 1.79 | 2.92 | +1.12 | Sạch |
| sequence_04 | cam05 | 3.08 | 2.31 | −0.78 | Sạch *(trừ box `T5` quá dài `l=9.50m`)* |
| sequence_05 *(hold-out)* | cam01 | 5.43 *(f12–19: ~13.0)* | 3.19 *(f12–19: ~12.8)* | −2.25 | **Lệch calibration (`calib_step` từ f12)** |
| sequence_05 *(hold-out)* | cam03 | 2.29 | 2.62 | +0.33 | Sạch |
| sequence_05 *(hold-out)* | cam05 | 2.18 | 2.09 | −0.09 | Sạch |

## 5. Phân tích Nhánh C (CUSUM, hồi quy theo tốc độ và Recall)

1. **CUSUM phát hiện điểm đổi calibration (`k = 4.0 px, h = 15.0 px` từ `sequence_02`):**
   - `sequence_01 cam03`: vượt ngưỡng `h` tại đúng **`frame 8`** (`S_max = 182.4 px`).
   - `sequence_05 cam01` *(hold-out)*: vượt ngưỡng `h` tại **`frame 13`** (bước nhảy khởi phát ở **`frame 12`**, `12.4–14.6 px`).
   - Tất cả 13 cặp `seq × cam` còn lại đều giữ `S_max ≤ 5.0 px`.
2. **Hồi quy tuyến tính `residual_px = a × speed_ms + b`:**
   - `sequence_01 cam03`: `a = −0.127 px/(m/s)`, `b = 13.21 px` → **calibration**.
   - `sequence_05 cam01`: `a = −0.197 px/(m/s)`, `b = 7.91 px` → **calibration**.
   - `sequence_03 cam05`: `a = +1.981 px/(m/s)`, `b = 1.28 px` → **đồng bộ thời gian** (ước lượng trễ **`+200 ms`**, giảm trung vị xe chạy từ `9.59 → 2.50 px`).
   - Các camera sạch còn lại: `|a| ≤ 0.115 px/(m/s)`, `b ∈ [2.06, 4.10] px`.
3. **Nhánh C — Recall ước lượng:**
   - Trên tập thực hành `sequence_01..04`: `recall = 7 / 7` (bắt đủ 7 lỗi xác nhận: `seq01 cam03 calib f8–19`, `seq01 T3 size_drift f10–19`, `seq03 cam05 sync ~200 ms`, `seq03 T2 yaw_flip f6–9`, `seq03 T4/T6 ID swap f11–12`, `seq04 T5 size_plausible l=9.50m`, `seq04 T90 ghost f4–11`).
   - Trên tập hold-out `sequence_05`: `recall = 2 / 2` lỗi độc lập (`cam01 calib f12–19` và `T3 ↔ T8 ID swap f14–15`), không phát sinh cờ sai trên `cam03`/`cam05`.
