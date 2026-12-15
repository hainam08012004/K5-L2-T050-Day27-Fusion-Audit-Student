# Quyết định bàn giao · Day 27

Quyết định được lập theo **đơn vị nhỏ nhất đúng** (tách riêng camera/đoạn frame bị lỗi cảm biến với track bị lỗi nhãn 3D) để tránh Hold hoặc Rework oan toàn bộ lô dữ liệu sạch.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| sequence_01 | `cam03` từ `frame 8–19` | **Rework** (`SNS`) | `calib_step = 1.10 deg` (lệch trung vị `18.9 px` xe đỗ, `20.4 px` xe chạy; CUSUM cắt ngưỡng `frame 8`; ước lượng góc xoay `+0.90°`; `IoU 2D-3D` T7=`0.44`, T9=`0.34`) | Hiệu chuẩn lại ngoại tham số `cam03` từ frame 8; chạy lại `calib_step` đạt `< 0.5°` (`≤ 8.7 px` trung vị) và `iou_2d_3d ≥ 0.5` |
| sequence_01 | `track 3` đoạn `frame 10–19` | **Rework** (`LBL`) | `size_drift = 25%` (`l` nhảy từ `4.35 m` lên `5.44 m`; `size_cv = 0.1111` vs ngưỡng `0.05`) | Chỉnh lại chiều dài cuboid `track 3` khớp điểm LiDAR (`~4.35 m`) trên `frame 10–19`, kiểm `size_cv < 0.05` |
| sequence_01 | `cam01`, `cam05` (trừ nhãn `track 3`) | **Release** *(sau khi sửa T3)* | `cam01`: xe đỗ `2.41 px`, xe chạy `2.01 px`; `cam05`: xe đỗ `2.44 px`, xe chạy `2.15 px` (`< 0.5°`) | Xác nhận `flags_01.csv` về `0` cờ sau khi sửa `cam03` và `track 3` |
| sequence_02 | Toàn bộ `cam01`, `cam03`, `cam05` (`frame 0–19`) | **Release** | `0` cờ trên cả 8 luật; xe đỗ `1.60–2.07 px`, xe chạy `2.31–3.06 px`; `size_cv = 0.0`, `max_dyaw = 0.0°`, LiDAR `336–618` điểm | Đạt chuẩn bàn giao ngay |
| sequence_03 | `cam05` đoạn `frame 0–19` | **Rework** (`SNS` / `PRC`) | `moving_only`: chênh `9.7 px` ở f0–9; toàn chuỗi xe đỗ `2.08 px` vs xe chạy `9.59 px` (`T10 = 79.8 px` f2, `T8 = 89.5 px` f13); hồi quy `a = +1.981 px/(m/s)`, ước lượng trễ **`+200 ms`** | Đồng bộ lại mốc thời gian `cam05` với LiDAR/nhãn; chạy lại `moving_only` đạt `moving - parked < 6.0 px` và `IoU ≥ 0.5` |
| sequence_03 | `track 2` (`frame 6–9`) & `track 4 ↔ 6` (`frame 11–12`) | **Rework** (`LBL`) | `T2`: `yaw_flip = 180.0°` ở f6–9; `T4` & `T6`: `implied_speed = 84.46 / 84.44 m/s` khi tráo vị trí ở f11–12 | Xoay lại hướng `T2` đúng `-180°` ở f6–9; gán lại đúng ID liên tục cho `T4` và `T6` từ f12–19; kiểm `cam01`, `cam03` sạch |
| sequence_04 | `track 5` (`frame 0–19`) & `track 90` (`frame 4–11`) | **Rework** (`LBL` / `MDL`) | `T5`: `l = 9.50 m` vượt `[3.0, 6.0] m` (lệch tâm `8.3 px`); `T90`: `0` điểm LiDAR suốt 8 frame, xác nhận trống trên cả `cam01` & `cam05` | Chỉnh lại chiều dài `T5` khớp xe con (`~4.5 m`) và xóa box ma `T90`; cảm biến `cam01`, `cam03`, `cam05` sạch (`1.79–3.08 px`) |
| sequence_05 *(hold-out)* | `cam01` từ `frame 12–19` | **Rework** (`SNS`) | `calib_step = 0.75 deg` (f12–19 nhảy `12.4–14.6 px`; xe đỗ `T5 = 11.8 px`, xe chạy `T7 = 10.9 px` ở f12; CUSUM cắt ngưỡng `f13`) | Hiệu chuẩn lại ngoại tham số `cam01` từ frame 12 sao cho độ lệch `< 0.5°` (`≤ 8.7 px` trung vị) |
| sequence_05 *(hold-out)* | `track 3 ↔ track 8` đoạn `frame 14–15` | **Rework** (`LBL`) | `implied_speed`: `T3 = 95 m/s`, `T8 = 91 m/s` khi tráo ID giữa xe đỗ `(18.9,-6.1)` và xe chạy `(14.3,1.8)` | Gán lại đúng track ID liên tục cho `T3` (xe đỗ) và `T8` (xe chạy) từ frame 15–19; `cam03` (`2.29–2.62 px`) và `cam05` (`2.09–2.18 px`) sạch về cảm biến |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.
