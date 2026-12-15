# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): T050
- Lớp / Level: L2
- Nhánh thực hiện: C
- Repo nhóm: `K5-L2-T050-Day27-Fusion-Audit-Student`

## Thành viên

Điền đầy đủ thành viên (nhóm 6 người: 1 trưởng nhóm và 5 thành viên). Dùng cột `Bí danh` (`P1` … `P6`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Nguyen Hai Nam | 2A202603309 | hainam08012004@users.noreply.github.com | P1 | Trưởng nhóm & Điều phối (giữ giờ, cập nhật tập trung `TEAM.md`, khóa `lock-d27`, merge nhánh, tổng hợp `group_report.md`, soát `submit`) |
|   2 | Do Thi Kim Oanh | 2A202604034 | 26ai.oanhdtk@vinuni.edu.vn | P2 | Trưởng guideline & Slide (`thresholds.yaml` từ phân bố, kiểm ảnh `seq01`/`seq05`, tổng hợp 6 slide `present.pdf`) |
|   3 | Do Anh Hoang | 2A202604061 | anhhoang100501@gmail.com | P3 | Người chạy lệnh & Kỹ thuật Python (`labkit`, `fusion_checks_l2.py` Nhánh B, `track_health_01..04.csv`, `flags_01..04.csv`, `flags_holdout.csv` sau `lock-d27`) |
|   4 | Hoang Gia Bao | 2A202603138 | 26ai.baohg@vinuni.edu.vn | P4 | Trưởng nhật ký (người duy nhất ghi `audit_log.csv` ≤ 30 lượt, kiểm ảnh `seq03`, viết `check_report.md` kèm CUSUM/hồi quy) |
|   5 | Nguyen Thanh Dat | 2A202603258 | nguyenthanhdatvn2005@gmail.com | P5 | Trưởng QC & Kiểm chứng Hold-out (kiểm ảnh `seq03`/`seq05`, lập `qc6.csv` và `decision.md` theo đơn vị nhỏ nhất) |
|   6 | Dang Thi Van Ly | 2A202603315 | Dang-Van-Ly@users.noreply.github.com | P6 | Chuyên viên kiểm chứng hình ảnh & Xưởng CVAT (T1 `seq01 f0`, kiểm ảnh `seq01`/`seq04`, `cvat_features.md` và `ket-qua/tinh-nang/`) |

Phân công theo dõi sequence 01–05: P2 & P3 phụ trách `sequence_01..02` và hold-out ID swap; P4 & P5 phụ trách `sequence_03` và hold-out `cam01`; P6 phụ trách `sequence_01`/`04` và Xưởng CVAT; P1 điều phối và giữ `TEAM.md` tập trung. Trưởng nhật ký (P4) là người duy nhất ghi `ket-qua/audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: Track 1 (`pos=(9.9, -5.9, -1.0)`, `371` điểm LiDAR) và Track 2 (`pos=(14.2, 4.8, -1.0)`, `368` điểm LiDAR) — trên cả `cam01`, `cam03`, `cam05` hình chiếu cuboid ôm khít thân xe trên ảnh và khớp với box phát hiện 2D, điểm LiDAR nằm gọn trong box.
- Xe chạy track: Track 8 (`speed=10.74 m/s`, `376` điểm LiDAR) và Track 9 (`speed=6.77 m/s`, `364` điểm LiDAR) — hình chiếu cuboid trên `cam01`, `cam03`, `cam05` khớp thân xe và box 2D ở frame 0.
- Nhân chứng đang bất đồng (nếu có): Không có bất đồng tại frame 0 của `sequence_01` (ba nhân chứng điểm LiDAR, ảnh và cuboid đồng ý trên cả 3 camera với độ lệch trung vị 1.2–1.5 px).

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A202603309_NguyenHaiNam.md`.
