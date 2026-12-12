# 01. Cấu hình GitHub Project, Labels và Biểu mẫu Issue

## 1. Thông tin chung & Đường dẫn liên kết
- **Nhóm:** `nhom6-66httt2`
- **Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **URL GitHub Project (Public):** https://github.com/users/DinhDat06/projects/3
- **URL Tab Issues của kho Fork:** https://github.com/DinhDat06/project-qldacnttt/issues
- **URL Quản lý Labels:** https://github.com/DinhDat06/project-qldacnttt/labels

---

## 2. Bộ nhãn phân loại chuẩn (Labels)

| Nhóm nhãn | Tên Label | Mô tả |
|---|---|---|
| Loại công việc | `type:research` | Nghiên cứu, khảo sát tài liệu và dữ liệu |
| Loại công việc | `type:docs` | Biên soạn, cập nhật tài liệu dự án |
| Loại công việc | `type:design` | Thiết kế kiến trúc, giao diện, cơ sở dữ liệu |
| Loại công việc | `type:dev` | Phát triển mã nguồn AI, API, Web |
| Loại công việc | `type:test` | Kiểm thử, đánh giá mô hình và hệ thống |
| Loại công việc | `type:change-request` | Yêu cầu thay đổi phạm vi dự án |
| Mức độ ưu tiên | `priority:high` | Mức độ ưu tiên cao |
| Mức độ ưu tiên | `priority:medium` | Mức độ ưu tiên trung bình |
| Mức độ ưu tiên | `priority:low` | Mức độ ưu tiên thấp |
| Kiểm soát trạng thái / phạm vi | `blocked` | Công việc đang bị chặn bởi phụ thuộc hoặc vấn đề kỹ thuật |
| Kiểm soát trạng thái / phạm vi | `out-of-scope` | Hạng mục nằm ngoài phạm vi dự án |

---

## 3. Biểu mẫu mô tả Issue chuẩn (Issue Template)

Mọi Issue tạo mới cho các gói công việc WBS Cấp 3 cần tuân thủ cấu trúc tiêu đề và nội dung 5 mục bắt buộc sau:

**Tiêu đề chuẩn:** `[WBS-x.y.z] <Tên gói công việc>`

```markdown
## 1. Mã WBS
- **Mã gói công việc:** WBS-x.y.z
- **Giai đoạn (Milestone):** GĐ... - <Tên giai đoạn>

## 2. Mô tả công việc
<Mô tả ngắn gọn nội dung cần thực hiện theo Từ điển WBS.>

## 3. Sản phẩm đầu ra (Deliverable)
- <Tên tệp / module / kết quả bàn giao cụ thể>

## 4. Phụ thuộc công việc
- Depends on #<id> (hoặc: Không có)

## 5. Tiêu chí nghiệm thu (Acceptance Criteria)
- [ ] <Tiêu chí kiểm chứng 1>
- [ ] <Tiêu chí kiểm chứng 2>
```

---

## 4. Danh sách Milestones (trạng thái xác minh)

| Milestone (WBS Cấp 2) | Mô tả | Hạn hoàn thành (Due date) | Trạng thái trên Project |
|---|---|---|---|
| Chưa cấu hình | Chưa có milestone được xác minh trên Project #3 | Chưa có | Chưa thiết lập |

---

## 5. Custom Fields & Views (trạng thái xác minh)

- **Status:** Project #3 hiển thị các trạng thái công việc `Todo`, `In Progress`, `In Review`, `Done`; CR-01 được đóng với trạng thái `Not planned`.
- **Các cột đang thấy trong view Backlog:** `Assignees`, `Status`, `Linked pull requests`, `Sub-issues progress`, `Iteration`, `Estimate`, `Start date`, `Target date`. Các ô Estimate/Start date/Target date của Issue WBS hiện có đang trống.
- **Priority:** không thấy cột Priority trong view Backlog; chưa xác minh có field Priority được cấu hình nhưng đang ẩn hay không.
- **Views hiện có:** `Backlog` (layout dạng bảng, nhưng chưa có view mang tên `Table`), `Board`, `Current iteration`, `Roadmap`, `My items`. Task yêu cầu `Table`, `Board`, `Roadmap`; hiện có bảng Backlog nhưng tên chưa khớp chính xác yêu cầu.

---

## 6. Ảnh chụp minh chứng (Nhiệm vụ 2.6)

**Chưa có ảnh được lưu trong repository:** thư mục `images/` và các tệp dưới đây chưa được tạo. Cần bổ sung ảnh chụp thật từ Project/Issue, mỗi ảnh dưới 2 MB; không dùng ảnh giả hoặc placeholder để thay minh chứng.

- `images/table_view.png` — chờ chụp view bảng (Backlog hiện là layout bảng).
- `images/board_view.png` — chờ chụp Board.
- `images/roadmap_view.png` — chờ chụp Roadmap.
- `images/issue_review_sample.png` — chờ chụp Issue đã review hoặc CR-01.

Tình trạng Task 2.6: hồ sơ hiện phản ánh dữ liệu GitHub đã xác minh; chưa đạt nghiệm thu đầy đủ do 34/38 gói WBS chưa có Issue, milestone/estimate/ngày chưa được nhập và thiếu 4 ảnh minh chứng.
