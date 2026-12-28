# 01. Cấu hình GitHub Project, Labels và Biểu mẫu Issue

## 1. Thông tin chung & Đường dẫn liên kết
- **Nhóm:** `nhom6-66httt2`
- **Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **URL GitHub Project (đọc công khai):** https://github.com/users/DinhDat06/projects/3
- **URL Tab Issues của kho Fork:** https://github.com/DinhDat06/project-qldacnttt/issues
- **URL Quản lý Labels:** https://github.com/DinhDat06/project-qldacnttt/labels

> Phiên GitHub đã đăng nhập có quyền ghi. Đã tạo đầy đủ 17 Milestones WBS. Toàn bộ 38/38 WBS Issues đã được liên kết vào GitHub Project #3. Custom Field `Priority` là Single select với `High`, `Medium`, `Low`. Views Table, Board và Roadmap đã có ảnh minh chứng. Đối chiếu lại ngày 28/12/2026.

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
| Kiểm soát tiến độ | `critical-path` | Gói nằm trên đường găng (TF = 0), màu `#B60205`; gắn cho 16 Issue theo Task 04 |

> **Đối chiếu kho Fork:** Trang Labels hiện có đủ 12 nhãn trong bảng này.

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

| Milestone (WBS cấp 2) | Issue đang gắn | Due date | Đã đóng / Tổng |
|---|---|---|:---:|
| WBS 1.1 - Khởi tạo dự án và tổ chức nhóm | #1, #3, #5 | 06/12/2026 | 3/3 |
| WBS 1.2 - Hoạch định và kiểm soát phạm vi | #2, #6, #7 | 23/12/2026 | 3/3 |
| WBS 1.3 - Quản lý tiến độ, rủi ro và điều phối | #8, #9, #10 | 02/01/2027 | 1/3 |
| WBS 2.1 - Khảo sát bài toán và nghiên cứu AI | #11, #12 | 16/12/2026 | 0/2 |
| WBS 2.2 - Phân tích yêu cầu và ràng buộc | #13, #14 | 20/12/2026 | 0/2 |
| WBS 2.3 - Thiết kế kiến trúc nguyên mẫu | #15, #16 | 31/12/2026 | 0/2 |
| WBS 3.1 - Thu thập và chuẩn bị bộ dữ liệu | #17, #18 | 22/12/2026 | 1/2 |
| WBS 3.2 - Phân tích và trích xuất đặc trưng | #19, #20 | 08/01/2027 | 1/2 |
| WBS 3.3 - Huấn luyện và đánh giá mô hình AI | #21, #22, #23 | 21/01/2027 | 0/3 |
| WBS 4.1 - Thiết lập môi trường và cấu trúc mã nguồn | #24, #25 | 09/12/2026 | 0/2 |
| WBS 4.2 - Xây dựng thành phần xử lý và dự đoán | #26, #27 | 29/01/2027 | 0/2 |
| WBS 4.3 - Xây dựng giao diện minh họa | #28, #29 | 15/02/2027 | 0/2 |
| WBS 5.1 - Lập kế hoạch và bộ kịch bản kiểm thử | #30, #31 | 28/12/2026 | 0/2 |
| WBS 5.2 - Thực thi kiểm thử hệ thống | #32, #33 | 21/02/2027 | 0/2 |
| WBS 5.3 - Xử lý lỗi và nghiệm thu phạm vi | #34, #35 | 03/03/2027 | 0/2 |
| WBS 6.1 - Hoàn thiện tài liệu | #39, #36 | 07/03/2027 | 0/2 |
| WBS 6.2 - Trình diễn và bàn giao | #37, #38 | 10/03/2027 | 0/2 |

Đủ 17 Milestone; 38/38 Issue WBS đã gắn Milestone và Due date khớp ngày kết thúc của gói cuối trong từng nhóm (Task 04). Milestone WBS 1.1 và 1.2 đã đóng hết Issue nhưng Milestone còn mở, PM có thể đóng.

---

## 5. Custom Fields & Views (trạng thái xác minh)

- **Status:** Project #3 dùng các trạng thái công việc `Todo`, `In Progress`, `In Review`, `Done`; CR-01 được đóng với trạng thái `Not planned`.
- **Custom Field `Priority`:** Single select, các option `High`, `Medium`, `Low`. Mức ưu tiên hiện thể hiện bằng label `priority:high`, `priority:medium`, `priority:low`; trường `Priority` trên Project chưa được điền cho Issue nào.
- **Custom Fields:** `Estimate` lấy theo E của bảng PERT (Task 03); `Start date`, `Target date` theo Schedule Baseline (Task 04).
- **Views:** view bảng Table, Board, Roadmap và My items đã được sử dụng; Table được nhóm theo Status.

---

## 6. Ảnh chụp minh chứng (Nhiệm vụ 2.6)

**Đã có ảnh chụp minh chứng mới trong repository:** các ảnh dưới đây là screenshot thực tế từ GitHub Project/Issue và mỗi ảnh dưới 2 MB.

- `images/table_view.png` — view bảng Backlog/Table.
- `images/board_view.png` — view Board.
- `images/roadmap_view.png` — view Roadmap.
- `images/issue_review_sample.png` — Issue #1 đã hoàn thành với các tiêu chí `[x]` và có bình luận duyệt của Agent A.

Tình trạng Task 2.6 (kiểm tra ngày 28/12/2026):
- 17 Milestone và 38/38 WBS Issues đã có đủ trên kho Fork và Project #3.
- Board dùng 4 cột `Todo`, `In Progress`, `In Review`, `Done`: 29 Issue ở `Todo`, 9 Issue WBS và CR-01 ở `Done`.
- `Estimate`, `Start date`, `Target date` đã nhập cho 38/38 Issue; tổng `Estimate` là 345.99 giờ.
- Đã có đủ 4 ảnh minh chứng.
