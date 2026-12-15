# Xưởng tính năng CVAT · Nhóm T050

Chỉ ghi số tổng hợp. Không dán ảnh, ảnh chụp màn hình hay nhãn gốc.

## Nhật ký chỗ đau khi dùng CVAT

| # | Đang làm gì | Tốn bao nhiêu (click / giây / frame phải lướt) | Mong CVAT làm gì | Bản trả phí có chưa? |
| --- | --- | --- | --- | --- |
| 1 | Tìm frame bắt đầu lệch calibration trên `sequence_01 cam03` | Phải lướt qua 20 frame × 3 camera (~18–20 click chuyển frame & camera, ~90 giây) mới định vị được mốc `frame 8` | Có bảng đèn tín hiệu frame × camera báo ô đỏ khi độ lệch vượt 0.5° (`8.7 px`) và nhảy thẳng tới frame chuyển bậc | không (bản trả phí có Reports theo job nhưng không có ma trận lệch chiếu theo frame/camera) |
| 2 | Phân biệt lệch calibration với lệch đồng bộ trên `sequence_03 cam05` | Phải so từng cặp xe đỗ (`T1`) và xe chạy (`T10`, `T8`) ở nhiều frame, mất ~12 click chuyển góc nhìn & đo thủ công (~75 giây) | Tự tách nhóm xe đỗ / xe chạy trên cùng camera, tính trung vị và ước lượng góc lệch / độ trễ `Δt` | không |
| 3 | Kiểm tra box ma `T90` (`sequence_04`) và nhảy hướng `T2` (`sequence_03`) | Phải mở 2 camera (`cam01`, `cam05`) và rà qua nhiều frame trống (`20 frame`), mất ~10 click | Cảnh báo ngay trên timeline những track có `< 10` điểm LiDAR hoặc `yaw` nhảy `> 120°`, lọc task chỉ gồm frame bị cờ | không rõ (không có kiểm tra vật lý & điểm LiDAR theo frame) |

## Thẻ 1 · Đèn tín hiệu & Bác sĩ hợp nhất Camera–LiDAR (Fusion Doctor)

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn và chỗ đau số 1 & 2 trong nhật ký |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_01` · `cam03` · frame `8–19` (lệch `18.9 px` trên xe đỗ và `20.4 px` trên xe chạy, CUSUM cắt ngưỡng ở `frame 8`) và `sequence_03` · `cam05` · frame `0–19` (xe đỗ `2.08 px`, xe chạy `9.59 px`, `T10` lệch `79.8 px` tại f2) |
| Họ lỗi | calibration / đồng bộ / thao tác CVAT |
| Người gán nhãn đang khổ ở đâu | Khi thấy cuboid chiếu lệch trên ảnh 2D trong CVAT, người kiểm phải tự rà từng frame và tự so xe đỗ/xe chạy bằng mắt mới biết lỗi do calibration hay do đồng bộ và bắt đầu từ frame nào. |
| Hành vi mong muốn trong CVAT | Khi mở job 3D, CVAT hiển thị ngay lưới đèn tín hiệu frame × camera kèm chẩn đoán tự động "lệch calibration (ước lượng độ xoay) từ frame k" hoặc "lệch đồng bộ (ước lượng Δt ms)" để người duyệt nhảy thẳng tới đúng frame nghi ngờ. |
| CVAT hiện có | Từ v2.84.0 đã chiếu được cuboid 3D lên ảnh ngữ cảnh (`camXX.jpg` + `camXX.jpg.json`) khi có đủ ngoại/nội tham số. |
| Còn thiếu | Thiếu bảng thống kê sai số chiếu theo frame × camera và chẩn đoán calibration vs sync (liên quan `cvat#11396`, `cvat#5227`). |
| Tier | ⭐⭐⭐ (ghép ⭐ Đèn tín hiệu camera + ⭐⭐ Bác sĩ xe đỗ/xe chạy + ⭐⭐⭐ Tự hiệu chỉnh góc & ước lượng độ trễ) |

## Thẻ 2 · Thước đo đồng thuận 2D–3D & Lọc frame nghi ngờ

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn `sequence_01` (`T7`, `T9`), `sequence_03` (`T8`, `T10`) và chỗ đau số 1 |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_03` · `T8` · `cam05` · frame `12–15` · `IoU 2D–3D = 0.13` (luật `moving_only` dừng ở f9 nhưng `iou_2d_3d` vẫn bắt được ở f12–15); `sequence_01` · `T7` · `cam03` · frame `15–19` · `IoU = 0.44` |
| Họ lỗi | calibration / đồng bộ / thao tác CVAT |
| Người gán nhãn đang khổ ở đâu | Phải lướt toàn bộ 20 frame của một sequence trong khi phần lớn frame sạch, bỏ sót các đoạn cuối sequence khi số lượng xe chạy còn ít. |
| Hành vi mong muốn trong CVAT | Khi tải `labels.json` và `detections_2d.json`, CVAT tính IoU giữa hộp chiếu 3D và detection 2D theo từng camera, đánh dấu các frame có IoU < 0.5 để người duyệt chỉ mở đúng các frame nghi ngờ. |
| CVAT hiện có | Cho phép lọc hoặc nhảy theo frame/issue ở task 2D (`POST /api/issues`). |
| Còn thiếu | Chưa tự tính đồng thuận 2D–3D giữa hình chiếu cuboid và box 2D, và tab Issues chưa hiển thị trực tiếp trong workspace 3D Standard. |
| Tier | ⭐⭐ |

## Thẻ 3 · Kiểm tra hỗ trợ LiDAR & Vật lý track theo chuỗi thời gian

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi nhãn `sequence_04 T90`, `sequence_03 T2`, `sequence_03 T4/T6` và chỗ đau số 3 |
| Lỗi thật hoặc chỗ đau hôm nay | `sequence_04` · `T90` · frame `4–11` (`0` điểm LiDAR bên trong box); `sequence_03` · `T2` · frame `6–9` (`yaw` nhảy `180.0°`); `sequence_03` · `T4/T6` · frame `11–12` (vận tốc suy diễn `84.4 m/s`) |
| Họ lỗi | ghost / yaw lật / ID swap / vật lý |
| Người gán nhãn đang khổ ở đâu | Khi một box ma xuất hiện ở 1 góc khuất hoặc một track bị lật 180° giữa chuỗi, hộp đối xứng hình chữ nhật khiến mắt thường dễ bỏ qua nếu không có cảnh báo số điểm LiDAR hoặc mũi hướng/gia tốc. |
| Hành vi mong muốn trong CVAT | Khi lưu hoặc chuyển frame, CVAT đếm số điểm LiDAR bên trong cuboid và kiểm tra tính liên tục hướng/vị trí giữa hai frame liền kề để cảnh báo ngay khi điểm rơi về 0 hoặc bước nhảy vượt ngưỡng vật lý. |
| CVAT hiện có | Hiển thị điểm LiDAR và cuboid 3D theo từng frame. |
| Còn thiếu | Bản Community và trả phí đều chưa hỗ trợ kiểm tra ràng buộc vật lý (vận tốc, số điểm hỗ trợ LiDAR tối thiểu, lật hướng đột ngột) trực tiếp trên track 3D. |
| Tier | ⭐⭐ |

---

## Tính năng đã làm thật: thẻ số 1

**Chạy lại (≤ 5 dòng, từ gốc repo):**

```bash
python ket-qua/tinh-nang/fusion_doctor.py --pack data --flags-dir ket-qua --out ket-qua/tinh-nang/fusion_doctor_report.html
```

**Đầu ra:** Báo cáo HTML tĩnh `ket-qua/tinh-nang/fusion_doctor_report.html` (không chứa ảnh dữ liệu) kèm tóm tắt in ra màn hình: bảng trung vị xe đỗ / xe chạy, hệ số hồi quy `a` & `b`, frame điểm đổi CUSUM, góc xoay ước lượng / độ trễ `Δt` ước lượng và lưới đèn tín hiệu xanh/vàng/đỏ theo từng frame × camera.

**Số đo trước / sau:**

| Sequence | Trước (cách cũ của nhóm) | Sau (có tính năng) | Ghi chú |
| --- | --- | --- | --- |
| 01 | Phải rà 20 frame (`60` ô frame×cam) để dò mốc nhảy calib | Chốt đúng **`5/20` frame trọng tâm** `[8, 10, 15, 17, 19]` và ước lượng `cam03` xoay **`+0.90°`** từ f8 (hiệu chỉnh về `2.24 px`) | Giảm `75%` số frame cần mở rà |
| 02 | Mở kiểm tra chéo dù sạch | Báo **`0/20` frame** (0 cờ, `max_S <= 5.0 px`, cả 3 cam xanh/vàng nhẹ) | Chỉ tốn tối đa 2 lượt kiểm xác nhận sạch |
| 03 | Phải so tay từng cặp đỗ/chạy trên `cam05` | Chốt đúng **`8/20` frame trọng tâm**, hồi quy `a=+1.981` và ước lượng **`Δt = +200 ms`** (sai số chạy giảm từ `9.59 → 2.50 px`) | Định lượng được độ trễ thay vì chỉ biết "có lệch" |
| 04 | Tự rà cả 20 frame tìm track kích thước lạ và box ma | Lọc ra **`4/20` frame biên** `[0, 4, 11, 19]` ứng với `T5` và `T90` | Tổng cộng còn **`17/80` frame** phải duyệt trên cả 4 seq |

**Giới hạn đã biết:** Phép ước lượng góc (`estimate_yaw_offset`) chỉ quét xoay quanh trục thẳng đứng (yaw) của camera dựa trên các track đứng yên nên chưa ước lượng được sai lệch pitch/roll hoặc trường hợp toàn bộ cảnh không có xe đỗ; phép ước lượng `Δt` giả định vận tốc tuyến tính giữa 2 frame liên tiếp và chưa chạy trên `sequence_05`.

**Dùng AI?** Không

**Tốn lượt mở ảnh?** Không (chỉ dùng dữ liệu chiếu hình học và thống kê số liệu, `0` lượt mở ảnh phát sinh thêm ngoài `19` lượt đã ghi trong `audit_log.csv`).
