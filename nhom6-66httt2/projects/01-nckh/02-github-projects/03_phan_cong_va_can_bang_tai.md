# 03. Phân Công, Cân Bằng Tải Và Mô Phỏng Vòng Đời Issue

## 1. Thống kê tải công việc theo Issue hiện có

Số liệu là ảnh chụp 25 Issue WBS hiện được gắn vào GitHub Project #3; CR-01 được thống kê riêng vì không thuộc WBS. Estimate trên các hàng của Project chưa được nhập, nên không thể kết luận tải theo effort.

| Thành viên | GitHub Username | Số Issue WBS phụ trách | Issue | Tổng Estimate | Đánh giá hiện trạng |
| --- | --- | ---: | --- | --- | --- |
| Nguyễn Đình Đạt (PM) | `DinhDat06` | 4 | #3, #5, #8, #10 | Chưa xác định (ô Estimate trống) | Cả 4 đang Todo. |
| Khuất Duy Sơn (BA) | `SonKhuat080706` | 5 | #1, #2, #11, #13, #14 | Chưa xác định (ô Estimate trống) | #1 và #2 Done; #11, #13, #14 đang Todo. Đã xác nhận nhận việc trên #11, #13, #14. |
| Chu Văn Minh (Dev/AI) | `minhhihi01` | 14 | #6, #12, #15, #16, #17, #18, #19, #20, #21, #22, #23, #24, #25, #26 | Chưa xác định (ô Estimate trống) | Cả 14 đang Todo. |
| Đỗ Mạnh Hùng (QA/PMO) | `glitchez1761` | 2 | #7, #9 | PERT 14.66 giờ; Estimate field trên Project chưa đồng bộ | Cả #7 và #9 Done/closed; trạng thái được kiểm tra ngày 2026-12-14. |

**Đánh giá cân bằng:** theo số lượng Issue WBS, phân bổ hiện tại là 4–5–14–2 (tổng 25). Đây chỉ là số Issue, không phản ánh effort; các ô Estimate đang trống và tổng Estimate hiển thị 0 trên Project nên chưa thể kết luận tải cân bằng theo khối lượng.

Ma trận tại [`02_bang_anh_xa_wbs_issues.md`](./02_bang_anh_xa_wbs_issues.md) hiện ánh xạ 25/38 mã WBS (65,8%); còn 13 mã chưa có Issue. Các Issue #24–#26 thuộc WBS 4.1.1–4.2.1, được giao cho `minhhihi01` và đang Todo; chưa có Estimate trong Project fields. Issue #26 đang chờ gắn Milestone WBS 4.2 khi mốc được tạo. [Issue #4 — CR-01](https://github.com/DinhDat06/project-qldacnttt/issues/4) được thống kê riêng, không có assignee và không thuộc tải WBS.

## 2. Báo cáo mô phỏng vòng đời Issue (Nhiệm vụ 2.4)

Hai Issue đã được xử lý theo chu trình `Todo → In Progress → In Review → Done` trên [GitHub Project #3](https://github.com/users/DinhDat06/projects/3). Trạng thái cuối được xác minh là Done/closed.

1. **Issue #1 — [WBS-1.1.1] Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`)**
   - [Issue #1](https://github.com/DinhDat06/project-qldacnttt/issues/1) — R: `SonKhuat080706`; sản phẩm: `nhom6-66httt2/danhsachnhom.md`.
   - Commit tài liệu tham chiếu: [`c2f7963`](https://github.com/DinhDat06/project-qldacnttt/commit/c2f7963e62de27d00437b93ac8dbfe737544f715).
2. **Issue #2 — [WBS-1.2.1] Xây dựng và thống nhất Tuyên bố phạm vi dự án**
   - [Issue #2](https://github.com/DinhDat06/project-qldacnttt/issues/2) — R: `SonKhuat080706`; sản phẩm: `projects/01-nckh/01-pham-vi-du-an/02_tuyen_bo_pham_vi.md`.
   - Commit tài liệu tham chiếu: [`6e4a0b4`](https://github.com/DinhDat06/project-qldacnttt/commit/6e4a0b45726dec99683b93ac8dbfe737544f715).

Commit [`7f22683`](https://github.com/DinhDat06/project-qldacnttt/commit/7f22683093e3baf594bda6339f85a16561b73093) lưu báo cáo mô phỏng và tham chiếu cả #1, #2. Các SHA này là bằng chứng commit tham chiếu, không thay thế lịch sử trạng thái và bình luận review trên từng Issue.

## 3. Báo cáo xử lý Change Request CR-01 (Nhiệm vụ 2.5)

- [Issue #4 — CR-01: Bổ sung ứng dụng di động native Android/iOS](https://github.com/DinhDat06/project-qldacnttt/issues/4).
- Quyết định mô phỏng: **Từ chối (Rejected — Out-of-Scope)**; giữ phạm vi baseline API/Web UI demo.
- Đã gắn nhãn `type:change-request` và `out-of-scope`; ghi quyết định/lý do trong Issue và đóng với lý do `not planned`.
- Không bổ sung WBS, Estimate hoặc Target Date cho CR-01 theo quyết định từ chối.

## 4. Giới hạn hiện trạng và việc cần bổ sung

Ma trận tại [`02_bang_anh_xa_wbs_issues.md`](./02_bang_anh_xa_wbs_issues.md) hiện ánh xạ 25/38 mã WBS; còn 13 mã chưa có Issue. Các Issue #11, #13 và #14 được giao cho `SonKhuat080706`; đã có bình luận xác nhận nhận việc, nhưng giữ Todo cho đến khi công việc thực sự bắt đầu. Các Issue #15–#26 được giao cho `minhhihi01` và hiện cũng ở Todo.

**Cập nhật phần QA/PMO của Đỗ Mạnh Hùng (2026-12-14):** Issue [#7](https://github.com/DinhDat06/project-qldacnttt/issues/7) và [#9](https://github.com/DinhDat06/project-qldacnttt/issues/9) đã được xác minh Done/closed, assignee `glitchez1761`, có labels và milestone, và các Acceptance Criteria đã được đánh dấu hoàn tất. PERT E lần lượt là 8.33 giờ và 6.33 giờ; Estimate/Start Date/Target Date trên Project chưa được xác minh là đã nhập. Hai Issue hiện chưa có bình luận xác nhận thời điểm bắt đầu; cần bổ sung trực tiếp trên GitHub nếu yêu cầu này chưa được ghi ở nơi khác.

Mô tả Issue #16 ghi 4 ngày (2026-12-12 đến 2026-12-14), Issue #17 ghi 8 giờ (2026-12-08 đến 2026-12-14), #18 ghi 8 giờ (2026-12-12 đến 2026-12-21), #19 ghi 12 giờ (2026-12-14 đến 2026-12-18), #20 ghi 12 giờ (2026-12-15 đến 2026-12-21), #21 ghi 12 giờ (2026-12-17 đến 2026-12-21), #22 ghi 12 giờ (2026-12-18 đến 2026-12-21), và #23 ghi 8 giờ (2026-12-20 đến 2026-12-21). Đây là nội dung mô tả Issue, không phải giá trị đã nhập trong Project fields; ma trận vì thế vẫn để Estimate/Start Date/Target Date là Chưa nhập.

Nhóm cần tạo Issue cho các gói còn thiếu theo phân công thực tế; nhập Estimate/Start Date/Target Date sau khi thống nhất effort và baseline lịch; bổ sung 4 ảnh minh chứng và yêu cầu từng thành viên tự cập nhật dòng WBS/commit `[task02]` cá nhân. Chưa đủ căn cứ tuyên bố Task 2.6 hoàn tất hoặc cân bằng tải theo effort.
