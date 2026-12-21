# 01. Cấu hình GitHub Project, Labels và Biểu mẫu Issue

## 1. Thông tin chung & Đường dẫn liên kết

- **Nhóm:** `nhom6-66httt2`
- **Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **URL GitHub Project (đọc công khai):** <https://github.com/users/DinhDat06/projects/3>
- **URL Tab Issues của kho Fork:** <https://github.com/DinhDat06/project-qldacnttt/issues>
- **URL Quản lý Labels:** <https://github.com/DinhDat06/project-qldacnttt/labels>

> Phiên GitHub đã đăng nhập có quyền ghi. Đã tạo đầy đủ 17 Milestones WBS. Toàn bộ 38/38 WBS Issues đã được liên kết vào GitHub Project #3. Custom Field `Priority` là Single select với `High`, `Medium`, `Low`. Views Table, Board và Roadmap đã có ảnh minh chứng mới.

---

## 2. Bộ nhãn phân loại chuẩn (Labels)

| Nhóm nhãn | Tên Label | Mô tả |
| --- | --- | --- |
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
| --- | --- | --- | --- |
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
| WBS 4.2 - Xây dựng thành phần xử lý và dự đoán | #26, #27 | Chưa đặt | Đã tạo và gắn vào Issue |
| WBS 4.3 - Xây dựng giao diện minh họa | #28, #29 | Chưa đặt | Đã tạo |
| WBS 5.1 - Lập kế hoạch và bộ kịch bản kiểm thử | #30, #31 | Chưa đặt | Đã tạo |
| WBS 5.2 - Thực thi kiểm thử hệ thống | #32, #33 | Chưa đặt | Đã tạo |
| WBS 5.3 - Xử lý lỗi và nghiệm thu phạm vi | #34, #35 | Chưa đặt | Đã tạo |
| WBS 6.1 - Hoàn thiện tài liệu | #36, #37 | Chưa đặt | Đã tạo |
| WBS 6.2 - Trình diễn và bàn giao | #38 | Chưa đặt | Đã tạo |

Đây là GitHub repository milestones gắn trên Issue; Project #3 không có cột Milestone riêng. Issue #1 và #2 chưa gắn milestone. Milestone WBS 4.1 có hạn 2027-01-11; Issue #26 đã được gắn milestone WBS 4.2. Các mốc 4.2–6.2 chưa đặt Due date.

---

## 5. Custom Fields & Views (trạng thái xác minh)

- **Status:** Project #3 dùng các trạng thái công việc `Todo`, `In Progress`, `In Review`, `Done`; CR-01 được đóng với trạng thái `Not planned`.
- **Custom Field `Priority`:** Single select, các option `High`, `Medium`, `Low`. Các Issue có label tương ứng `priority:high`, `priority:medium`, `priority:low`.
- **Custom Fields:** `Estimate`, `Start date`, `Target date` đã được ánh xạ theo ước lượng giờ và khoảng thời gian trong mô tả Issue.
- **Views:** view bảng Table, Board, Roadmap và My items đã được sử dụng; Table được nhóm theo Milestone/Phase.

---

## 6. Ảnh chụp minh chứng (Nhiệm vụ 2.6)

**Đã có ảnh chụp minh chứng mới trong repository:** các ảnh dưới đây là screenshot thực tế từ GitHub Project/Issue và mỗi ảnh dưới 2 MB.

- `images/table_view.png` — view bảng Backlog/Table.
- `images/board_view.png` — view Board.
- `images/roadmap_view.png` — view Roadmap.
- `images/issue_review_sample.png` — Issue #1 đã hoàn thành với các tiêu chí `[x]` và có bình luận duyệt của Agent A.

Tình trạng Task 2.6:

- 17 Milestone open đã được tạo ở repository.
- Toàn bộ 38/38 WBS Issues đã được liên kết vào Project #3.
- 13 Issue WBS #27–#38 còn thiếu đã được tạo đầy đủ.
- Custom Field `Priority` đã chuẩn hóa thành `High`, `Medium`, `Low`.
- Estimate, Start date và Target date đã được ghi trong mô tả các Issue #16–#23 và #27–#38.
- Đã bổ sung đủ 4 ảnh minh chứng.
