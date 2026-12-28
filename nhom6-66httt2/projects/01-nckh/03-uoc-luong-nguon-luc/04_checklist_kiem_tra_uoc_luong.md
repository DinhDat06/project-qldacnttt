# 04. Checklist Tự Kiểm Tra Ước Lượng Nguồn Lực (15 Tiêu Chí)

- **Dự án:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm:** `nhom6-66httt2` — Lớp: `QLDACNTT-66HTTT2`
- **Người tổng hợp & rà soát:** Nguyễn Đình Đạt (`DinhDat06` — PM)
- **Tài liệu đối chiếu:**
  - [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md)
  - [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md)
  - [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md)

---

## Nhóm A — Kiểm tra phạm vi và độ bao phủ ước lượng

- [x] **C01.** 100% gói công việc WBS Cấp 3 (In-Scope) và GitHub Issues tương ứng đều có dòng ước lượng nguồn lực (không bỏ sót gói nào).
  - *Minh chứng:* Bảng PERT tại Mục 3 của [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md) bao phủ đủ **38/38 gói WBS Cấp 3** (`1.1.1`–`6.2.2`), ánh xạ tương ứng với Issues `#1`–`#3` và `#5`–`#39`.
- [x] **C02.** Đã tính đủ các **công việc ẩn thường bị bỏ quên**: họp nhóm định kỳ, thu thập/làm sạch dữ liệu, tích hợp hệ thống, kiểm thử, sửa lỗi (bug fixing), viết báo cáo NCKH và chuẩn bị slide bảo vệ.
  - *Minh chứng:* Mục 2 của [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md) đã tính đủ vào các gói `1.3.3` (họp/điều phối), `3.1.2` (làm sạch dữ liệu), `4.3.2` (tích hợp), `5.1`–`5.2` (kiểm thử), `5.3.1` (sửa lỗi), `6.1.1` (báo cáo), `6.2.1` (slide/demo).
- [x] **C03.** Tuyệt đối không đưa hạng mục thuộc danh sách **Out-of-Scope** (Task 01) vào bảng ước lượng.
  - *Minh chứng:* Mục 1 của [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md) loại trừ rõ Issue `#4` (`CR-01`, Out-of-Scope) và không đưa bất kỳ hạng mục Out-of-Scope nào vào bảng tính.
- [x] **C04.** Đã tách bạch và ước lượng đủ cả nguồn lực nhân sự (Human) lẫn phi nhân sự (Hạ tầng/GPU, Phần mềm/API, Dữ liệu, Ngân sách); sử dụng đơn vị đo thống nhất toàn bảng.
  - *Minh chứng:* Đủ 4 nhóm RBS tại Mục 2 của [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md); đơn vị effort thống nhất là **giờ công (`person-hours`)**, ngân sách là **VNĐ**.

---

## Nhóm B — Kiểm tra phương pháp và độ tin cậy số liệu

- [x] **C05.** Mọi gói công việc WBS Cấp 3 đều áp dụng ước lượng 3 điểm PERT thỏa mãn `O <= M <= P` và tính chính xác `E = (O + 4M + P) / 6`, `sigma = (P - O) / 6`.
  - *Minh chứng:* Mục 2 & Mục 3 của [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md) tính đầy đủ `O`, `M`, `P`, `E`, `sigma` cho 38 gói (tổng `E = 346.00 giờ`).
- [x] **C06.** Các gói công việc có độ bất định cao (`sigma` lớn hoặc chênh lệch `P - O` lớn) đã được đánh dấu cảnh báo rủi ro tiến độ.
  - *Minh chứng:* Cột `sigma` được tính cho từng gói (cao nhất `2.67 giờ` ở `3.2.2` và `3.3.2`; `2.00 giờ` ở `1.3.3`, `3.2.1`, `3.3.1`, `4.2.2`, `4.3.1`, `5.3.1`).
- [x] **C07.** Có cột hoặc mục giải trình **Cơ sở ước lượng (Basis of Estimates)** rõ ràng (không điền số tròn cảm tính thiếu căn cứ).
  - *Minh chứng:* Cột *Gói công việc / cơ sở ước lượng (BoE)* trong bảng Mục 3 của [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md).
- [x] **C08.** Quỹ giờ làm việc áp dụng hệ số hiệu suất thực tế (`Focus Factor` 0.70–0.80), không giả định năng suất 100%; khoản **dự phòng rủi ro (10%–20%)** được tách thành dòng riêng, không giấu đệm tùy tiện.
  - *Minh chứng:* `Focus Factor = 0.75` tại Mục 4 của [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md); tách riêng **Contingency Reserve 15%** (`51.90 giờ`, tổng kế hoạch `397.90 giờ`) tại [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md).

---

## Nhóm C — Kiểm tra đánh giá năng lực thực tế và cân bằng nguồn lực

- [x] **C09.** Quỹ giờ khả dụng (`Available Hours`) của từng thành viên đã trừ lịch học chính khóa, lịch thi giữa kỳ/cuối kỳ và lịch bận cá nhân.
  - *Minh chứng / Lưu ý:* Mục 4 của [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md) ghi mức 16 giờ/tuần/người do nhóm thống nhất, có bảng diễn giải phần trừ lịch học, ôn thi và việc cá nhân. Các số này là giả định, từng thành viên cần xác nhận theo thời khóa biểu và lịch thi thật.
- [x] **C10.** Sau khi cân bằng tải, không có thành viên nào bị quá tải (`Utilization 30.79% – 34.40%` với khung 156 ngày, Available Hours `267.43 giờ/người`) và chênh lệch `Utilization %` giữa các thành viên chỉ `3.61` điểm phần trăm ≤ 20.
  - *Minh chứng / Lưu ý:* Mục 2 & Mục 3 của [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md) và mục 3.2, 4.2 của [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md). Theo khung 156 ngày (CR-02, đề xuất chờ duyệt): tổng Demand `346 giờ` thấp hơn Capacity nhóm `1069.71 giờ` (còn trống `723.71 giờ`; sau dự phòng 15% còn `671.81 giờ`). Trước cân bằng chênh lệch Utilization là `54.16` điểm phần trăm (Minh `66.81%`, Hùng `12.65%`) nên phương án Resource Smoothing vẫn được giữ để giảm chênh lệch tải và SPOF. Đây là mức tải tính trên tổng quỹ giờ của cả khung, chưa phải kiểm tra tải từng tuần theo baseline TH4.
- [x] **C11.** Đã hoàn thành **Skill Matrix**, chỉ rõ các **Skill Gap** và **Single Point of Failure**, kèm phương án đào tạo/dự phòng cụ thể.
  - *Minh chứng:* Mục 3 của [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md) lập bảng Skill Matrix (thang 1–5), nêu rõ Skill Gap (frontend/API, đánh giá ML) và SPOF (ML/pipeline, QA/PMO, phạm vi) cùng hướng xử lý Pair Work & Backup.
- [x] **C12.** Đã đánh giá tính khả thi của dữ liệu, cấu hình phần cứng/Cloud và chi phí; có phương án dự phòng miễn phí/khả thi nếu vượt hạn mức.
  - *Minh chứng:* Mục 2 của [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md) đánh giá đủ phần cứng cá nhân, Colab/Kaggle miễn phí, nguồn dữ liệu công khai và ràng buộc ngân sách `0 VNĐ`.

---

## Nhóm D — Kiểm tra tính đồng bộ với GitHub Projects và kỷ luật Git

- [x] **C13.** Trường `Estimate` và `Start Date`/`Target Date` trên **GitHub Projects** (Task 02) đã được cập nhật khớp với kết quả PERT sau cân bằng tải.
  - *Minh chứng / Lưu ý:* Kiểm tra trực tiếp trên GitHub Project #3 ngày 28/12/2026: `Estimate`, `Start date`, `Target date` của 38/38 Issue khớp bảng PERT và Schedule Baseline TH4; tổng `Estimate` là `345.99 giờ` (lệch `0.01` do làm tròn).
- [x] **C14.** 100% thành viên có tên trong `danhsachnhom.md` tự tham gia ước lượng phần việc của mình và có ít nhất **01 commit** mang mã `[task03]` từ tài khoản GitHub cá nhân.
  - *Minh chứng / Lưu ý:* `git log --grep="\[task03"` trên nhánh `nhom6-66httt2` có commit của cả 4 thành viên: Đạt, Sơn, Minh, Hùng.
- [x] **C15.** Không commit vào nhánh `main`, không sửa tệp gốc (`README.md`, `.gitignore`, `_template_nhom/`), không đẩy tệp rác (`~$*`, `*.zip`, `node_modules/`...).
  - *Minh chứng:* Toàn bộ 4 tệp Task 03 nằm đúng trong `nhom6-66httt2/projects/01-nckh/03-uoc-luong-nguon-luc/` trên nhánh `nhom6-66httt2`.
