# Báo cáo cá nhân — Do Thi Kim Oanh - 2A202604034

## 1. Thông tin thành viên

- Họ tên: Do Thi Kim Oanh
- MSSV: 2A202604034
- Email: 26ai.oanhdtk@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P2 — Trưởng guideline & Slide (`thresholds.yaml`, kiểm chứng ảnh `seq01`/`seq05`, tổng hợp 6 slide `ket-qua/present.pdf`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đề xuất toàn bộ 6 ngưỡng bắt buộc trong `ket-qua/thresholds.yaml`, tiêu biểu là `size_cv: 0.05` (`38/41` track `0.0000`, `2` track swap `0.0208–0.0210`, duy nhất `seq01 T3` `0.1111`) và `moving_speed_ms: 1.0` (tách `25` track tĩnh `0.00–0.75 m/s` khỏi `16` track chạy `6.77–13.36 m/s`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_05 / frame 14–15 / track 3 & track 8 / cam05` (`implied_speed = 95 / 91 m/s`) — **Đúng**, vì tại `frame 14` `T3` là xe đỗ bên phải `(18.9, -6.1)` và `T8` là xe chạy màu tím làn trái `(14.3, 1.8)`, nhưng sang `frame 15` hai ID này tráo chéo cho nhau (ngoài ra cũng đã xác nhận `seq01 f10 T3` `size_drift` `l=5.44 m`).
- Một lần đổi ý khi thấy số liệu mới: Lúc đầu tôi định hạ `moving_px` xuống `4.0 px` để nhạy hơn; nhưng khi kiểm tra sequence sạch `sequence_02` (chênh lệch theo frame đôi khi chạm `3.5 px`, trung vị cam `seq02 cam03` là `+1.46 px`), tôi giữ `moving_px: 6.0` — và trên hold-out `sequence_05` bộ ngưỡng khóa này không báo cờ giả nào trên `cam03`/`cam05` sạch.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Nhìn song song trung vị xe đỗ và xe chạy trên cùng camera: ở `seq01 cam03` và `seq05 cam01`, cả xe đỗ lẫn xe chạy cùng dịch ngang nhau (`15.8 px` / `11.8 px`); còn ở `seq03 cam05`, xe đỗ khớp (`2.08 px`) trong khi xe chạy trượt mạnh (`9.59 px`, `T10 = 79.8 px`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): Phụ trách toàn bộ `ket-qua/thresholds.yaml`, tổng hợp 6 slide `ket-qua/present.pdf`, và trực tiếp kiểm 5 lượt ảnh (`seq01 f10 T3` và `seq05 f14/f15 T3, T8`) ghi trong `ket-qua/audit_log.csv`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nằm ở **lệch đồng bộ thời gian** giữa timestamp camera và LiDAR/cuboid (xe đỗ đứng yên nên không chịu ảnh hưởng của `Δt`, chỉ xe chạy bị trượt theo vận tốc). Mã nguyên nhân là **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ `sequence_05` đúng vai trò tập kiểm chứng độc lập (hold-out), đánh giá trung thực tỷ lệ bắt lỗi và tỷ lệ báo giả của bộ ngưỡng đã chọn trên dữ liệu chưa từng thấy.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân gồm (1) **tráo ID giữa hai xe** ở 2 frame liền kề và (2) **lỗi vẽ sai vị trí cuboid** đột ngột ở một frame. Mở ảnh tại frame nhảy: nếu thấy track ID đó đang ôm vừa một xe khác ở làn/vị trí khác so với frame trước thì đó là tráo ID; nếu box nằm sai khỏi mọi xe thật thì là lỗi vị trí gán nhãn.
