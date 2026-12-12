# 03. Phân Công, Cân Bằng Tải Và Mô Phỏng Vòng Đời Issue

## 1. Thống kê tải công việc theo Issue hiện có

Số liệu dưới đây là ảnh chụp các Issue WBS đang được gắn vào GitHub Project #3; CR-01 được thống kê riêng vì không thuộc WBS. Estimate chưa được nhập trên từng hàng, nên không thể kết luận tải theo effort.

| Thành viên | GitHub Username | Số Issue WBS phụ trách | Issue | Tổng Estimate | Đánh giá hiện trạng |
|---|---|---:|---|---|---|
| Nguyễn Đình Đạt (PM) | `DinhDat06` | 2 | #3, #5 | Chưa xác định (ô Estimate trống) | Cả 2 ở Todo; đang nhận phần lớn Issue WBS đang mở. |
| Khuất Duy Sơn (BA) | `SonKhuat080706` | 2 | #1, #2 | Chưa xác định (ô Estimate trống) | 2 Issue đã Done; số lượng bằng DinhDat06 nhưng không có estimate để so effort. |
| Chu Văn Minh (Dev/AI) | `minhhihi01` | 0 | Chưa có | Chưa có dữ liệu | Chưa có Issue WBS được gán trong Project hiện tại. |
| Đỗ Mạnh Hùng (QA/PMO) | `glitchez1761` | 0 | Chưa có | Chưa có dữ liệu | Chưa có Issue WBS được gán trong Project hiện tại. |

**Đánh giá cân bằng:** theo số lượng Issue WBS hiện có, phân bổ là 2–2–0–0 nên chưa bao phủ đủ 4 thành viên. Các nhóm trạng thái Todo và Done đều hiển thị tổng Estimate = 0 trên Project; các ô Estimate từng Issue đang trống. Vì vậy không coi 0 là effort đã ước lượng và chưa thể đánh giá cân bằng theo khối lượng.

CR-01 là [Issue #4](https://github.com/DinhDat06/project-qldacnttt/issues/4), chưa được gán assignee và không thuộc tải WBS.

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

## 4. Giới hạn hiện trạng và việc cần bổ sung

Ma trận tại [`02_bang_anh_xa_wbs_issues.md`](./02_bang_anh_xa_wbs_issues.md) bao phủ 38 mã WBS nhưng hiện chỉ 4 mã có Issue tương ứng. Cần các thành viên tự tạo/cập nhật Issue và dòng ánh xạ của mình, điền Estimate/ngày/milestone trên Project, rồi tạo commit `[task02]` cá nhân theo hướng dẫn bài. Chưa có dữ liệu đủ để tuyên bố Task 2.6 hoàn tất hoặc 100% cân bằng tải.
