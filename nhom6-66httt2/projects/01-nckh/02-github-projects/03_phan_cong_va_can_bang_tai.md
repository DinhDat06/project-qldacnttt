# 03. Phân Công, Cân Bằng Tải Và Mô Phỏng Vòng Đời Issue

## 1. Thống kê tải công việc theo Issue

Số liệu lấy từ 38 Issue WBS trên GitHub Project #3 ngày 28/12/2026; CR-01 được thống kê riêng vì không thuộc WBS. Issue có hai người phụ trách được đếm cho cả hai, còn Estimate chia đều.

| Thành viên | GitHub Username | Số Issue WBS phụ trách | Issue | Tổng Estimate (giờ) | Đã đóng |
|---|---|---:|---|---:|---|
| Nguyễn Đình Đạt (PM) | `DinhDat06` | 11 | #3, #5, #8, #10, #12, #26, #30, #32, #33, #38, #39 | 82.33 | #3, #5 |
| Khuất Duy Sơn (BA) | `SonKhuat080706` | 12 | #1, #2, #11, #13, #14, #15, #17, #28, #31, #32, #36, #37 | 87.50 | #1, #2, #17 |
| Chu Văn Minh (Dev/AI) | `minhhihi01` | 9 | #6, #19, #20, #21, #22, #27, #34, #36, #37 | 92.00 | #6 |
| Đỗ Mạnh Hùng (QA/PMO) | `glitchez1761` | 12 | #7, #9, #16, #18, #23, #24, #25, #29, #31, #34, #35, #38 | 84.16 | #7, #9 |
| **Tổng** | — | **38** | 6 Issue có hai người phụ trách | **345.99** | **8 Issue** |

**Đánh giá cân bằng:** theo Estimate, mỗi người nhận từ 82.33 đến 92.00 giờ, chênh nhau 9.67 giờ sau khi cân bằng tải ở [Task 03](../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md). Trước cân bằng, Minh nhận 178.67 giờ và Hùng 33.83 giờ. Tổng lệch 0.01 giờ so với 346.00 do làm tròn. Đây là cân bằng trên tổng quỹ giờ, chưa phải kiểm tra tải từng tuần.

Ma trận tại [`02_bang_anh_xa_wbs_issues.md`](./02_bang_anh_xa_wbs_issues.md) ánh xạ đủ 38/38 mã WBS. [Issue #4 — CR-01](https://github.com/DinhDat06/project-qldacnttt/issues/4) đã bị từ chối và đóng.

## 2. Báo cáo mô phỏng vòng đời Issue (Nhiệm vụ 2.4)

Hai Issue đã được xử lý theo chu trình `Todo → In Progress → In Review → Done` trên [GitHub Project #3](https://github.com/users/DinhDat06/projects/3). Trạng thái cuối được xác minh là Done/closed.

1. **Issue #1 — [WBS-1.1.1] Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`)**
   - [Issue #1](https://github.com/DinhDat06/project-qldacnttt/issues/1) — R: `SonKhuat080706`; sản phẩm: `nhom6-66httt2/danhsachnhom.md`.
   - Commit tài liệu tham chiếu: [`c2f7963`](https://github.com/DinhDat06/project-qldacnttt/commit/c2f7963e62de27d00437b93ac8dbfe737544f715).
2. **Issue #2 — [WBS-1.2.1] Xây dựng và thống nhất Tuyên bố phạm vi dự án**
   - [Issue #2](https://github.com/DinhDat06/project-qldacnttt/issues/2) — R: `SonKhuat080706`; sản phẩm: `projects/01-nckh/01-pham-vi-du-an/02_tuyen_bo_pham_vi.md`.
   - Commit tài liệu tham chiếu: [`6e4a0b4`](https://github.com/DinhDat06/project-qldacnttt/commit/6e4a0b45726dec99683a75ab0dadb12d64937691).

Commit [`7f22683`](https://github.com/DinhDat06/project-qldacnttt/commit/7f22683093e3baf594bda6339f85a16561b73093) lưu báo cáo mô phỏng và tham chiếu cả #1, #2. Các SHA này là bằng chứng commit tham chiếu, không thay thế lịch sử trạng thái và bình luận review trên từng Issue.

## 3. Báo cáo xử lý Change Request CR-01 (Nhiệm vụ 2.5)

- [Issue #4 — CR-01: Bổ sung ứng dụng di động native Android/iOS](https://github.com/DinhDat06/project-qldacnttt/issues/4).
- Quyết định mô phỏng: **Từ chối (Rejected — Out-of-Scope)**; giữ phạm vi baseline API/Web UI demo.
- Đã gắn nhãn `type:change-request` và `out-of-scope`; ghi quyết định/lý do trong Issue và đóng với lý do `not planned`.
- Không bổ sung WBS, Estimate hoặc Target Date cho CR-01 theo quyết định từ chối.

## 4. Việc còn lại

- 30 Issue đang ở `Todo`, trong đó 10 Issue đã quá Target Date: #8, #11, #12, #13, #14, #15, #18, #24, #25, #30. Người phụ trách cần cập nhật trạng thái theo thực tế.
- Issue đổi người phụ trách sau cân bằng tải chưa có bình luận ghi lý do, E trước/sau và ngày cập nhật theo yêu cầu Task 03.
- Issue #9 (Risk Register) đã đóng nhưng kho chưa có tệp Risk Register; cần bổ sung.
