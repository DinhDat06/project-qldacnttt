# 01. Cấu hình GitHub Project, Labels và Biểu mẫu Issue

## 1. Thông tin chung & Đường dẫn liên kết
- **Nhóm:** `nhom6-66httt2`
- **Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **URL GitHub Project (đọc công khai):** https://github.com/users/DinhDat06/projects/3
- **URL Tab Issues của kho Fork:** https://github.com/DinhDat06/project-qldacnttt/issues
- **URL Quản lý Labels:** https://github.com/DinhDat06/project-qldacnttt/labels

> Phiên GitHub đã đăng nhập có quyền ghi. Đã tạo Milestones WBS 1.1, 1.2, 1.3, 2.1, 2.2, 2.3, 3.1, 3.2, 3.3, 4.1, 4.2, 4.3, 5.1, 5.2, 5.3, 6.1 và 6.2. Các WBS Issues #3, #5–#26 đã tạo; còn 13 WBS Issues chưa tạo. Các trường tùy chỉnh đã xác minh trên Project #3; Views Table, Board và Roadmap đã tồn tại và có ảnh minh chứng.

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

> **Đối chiếu kho Fork:** Trang Labels hiện có đủ 11 nhãn trong bảng này.

---

## 3. Biểu mẫu mô tả Issue chuẩn (Issue Template)

Mọi Issue tạo mới cho các gói công việc WBS Cấp 3 cần tuân thủ cấu trúc tiêu đề và nội dung 5 mục bắt buộc sau:

**Tiêu đề chuẩn:** `[WBS-x.y.z] <Tên gói công việc>`

```markdown
## 1. Mã WBS
- **Mã gói công việc:** WBS-x.y.z
- **Milestone / Phase:** WBS x.y - <Tên hạng mục cấp 2>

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

## 4. GitHub Issue Milestones (trạng thái xác minh)

| Milestone (WBS cấp 2) | Issue đang gắn | Due date | Trạng thái |
|---|---|---|---|
| WBS 1.1 - Khởi tạo dự án và tổ chức nhóm | #3, #5 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 1.2 - Hoạch định và kiểm soát phạm vi | #6, #7 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 1.3 - Quản lý tiến độ, rủi ro và điều phối | #8, #9, #10 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 2.1 - Khảo sát bài toán và nghiên cứu AI | #11, #12 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 2.2 - Phân tích yêu cầu và ràng buộc | #13, #14 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 2.3 - Thiết kế kiến trúc nguyên mẫu | #15, #16 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 3.1 - Thu thập và chuẩn bị bộ dữ liệu | #17, #18 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 3.2 - Phân tích và trích xuất đặc trưng | #19, #20 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 3.3 - Huấn luyện và đánh giá mô hình AI | #21, #22, #23 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 4.1 - Thiết lập môi trường và cấu trúc mã nguồn | #24 | 2027-01-11 | Đã tạo (#10) và gắn vào Issue |
| WBS 4.2 - Xây dựng thành phần xử lý và dự đoán | #26 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 4.3 - Xây dựng giao diện minh họa | Chưa có Issue | Chưa đặt | Đã tạo |
| WBS 5.1 - Lập kế hoạch và bộ kịch bản kiểm thử | Chưa có Issue | Chưa đặt | Đã tạo |
| WBS 5.2 - Thực thi kiểm thử hệ thống | Chưa có Issue | Chưa đặt | Đã tạo |
| WBS 5.3 - Xử lý lỗi và nghiệm thu phạm vi | Chưa có Issue | Chưa đặt | Đã tạo |
| WBS 6.1 - Hoàn thiện tài liệu | Chưa có Issue | Chưa đặt | Đã tạo |
| WBS 6.2 - Trình diễn và bàn giao | Chưa có Issue | Chưa đặt | Đã tạo |

Đây là GitHub repository milestones gắn trên Issue; Project #3 không có cột Milestone riêng. Issue #1 và #2 chưa gắn milestone. Milestone WBS 4.1 có hạn 2027-01-11; Issue #26 đã được gắn milestone WBS 4.2. Các mốc 4.2–6.2 chưa đặt Due date.

---

## 5. Custom Fields & Views (trạng thái xác minh)

- **Status:** Project #3 dùng các trạng thái công việc `Todo`, `In Progress`, `In Review`, `Done`; CR-01 được đóng với trạng thái `Not planned`. Các Issue WBS #3, #5–#26 hiện ở Todo; #1 và #2 đã Done.
- **Các trường đang hiển thị trong Project #3:** `Assignees`, `Status`, `Linked pull requests`, `Sub-issues progress`, `Iteration`, `Estimate`, `Start date`, `Target date`. Các trường này đã được xác minh trên view Table. Issue #16–#23 có ghi ước lượng, thời gian trong phần mô tả nhưng không thay cho giá trị Project fields; riêng #23 ghi 8 giờ, 2026-12-20 đến 2026-12-21 trong mô tả. Giá trị Estimate/Start date/Target date trên từng Issue cần tiếp tục nhập thống nhất theo baseline.
- **Priority:** chưa phải custom field trong Project #3; view hiện không hiển thị cột Priority. Priority tiếp tục được biểu diễn bằng labels `priority:high`, `priority:medium` và `priority:low`.
- **Views hiện có:** `Backlog` là layout Table; `Board`, `Current iteration`, `Roadmap`, `My items`. Table, Board và Roadmap đã có ảnh minh chứng thực tế trong thư mục `images/`.
---

## 6. Ảnh chụp minh chứng (Nhiệm vụ 2.6)

**Đã có ảnh chụp minh chứng trong repository:** các ảnh dưới đây là screenshot thực tế từ GitHub Project/Issue và mỗi ảnh dưới 2 MB.

- `images/table_view.png` — view bảng Backlog/Table.
- `images/board_view.png` — view Board.
- `images/roadmap_view.png` — view Roadmap.
- `images/issue_review_sample.png` — Issue CR-01 đã đóng với trạng thái `Not planned`.

Tình trạng Task 2.6:
- 17 Milestone open đã được tạo ở repository, gồm 10 milestone hiện hữu và 7 milestone còn thiếu.
- Issue #26 đã được gắn milestone WBS 4.2.
- Ma trận hiện ánh xạ 25/38 mã WBS; còn 13 gói chưa có Issue.
- Estimate, Start date và Target date cần tiếp tục nhập/xác nhận theo baseline trên Project.
- Đã bổ sung đủ 4 ảnh minh chứng.
