# 03. Biểu đồ Gantt và tối ưu tiến độ

> (đã cập nhật theo CR-02: khung 156 ngày, hạn 25/05/2027)

Tài liệu này chốt Schedule Baseline theo khối dữ liệu chuẩn TH4: dự án kết thúc `31/03/2027`, với hạn chót mới `25/05/2027` theo CR-02 đang chờ duyệt. Phương án nén chỉ là kịch bản dự phòng, không thay dòng baseline.

## 1. Biểu đồ Gantt chuẩn hóa

```mermaid
gantt
  title Lịch baseline 38 gói WBS
  dateFormat YYYY-MM-DD
  axisFormat %d/%m

  section 1.1
  Khởi tạo phạm vi :crit, w111, 2026-12-21, 2d
  Yêu cầu khởi đầu :w112, 2026-12-23, 4d
  Thu thập yêu cầu :w113, 2026-12-23, 2d
  Mốc 1.1 :milestone, m11, 2026-12-26, 0d

  section 1.2
  Phân tích yêu cầu :w121, 2026-12-27, 4d
  Thiết kế use case :w122, 2026-12-31, 8d
  Kiểm tra yêu cầu :w123, 2027-01-08, 5d
  Mốc 1.2 :milestone, m12, 2027-01-12, 0d

  section 1.3
  Nghiên cứu dữ liệu :w131, 2027-01-08, 5d
  Thẩm định dữ liệu :w132, 2027-01-13, 4d
  Thiết kế tập dữ liệu :w133, 2027-01-15, 8d
  Mốc 1.3 :milestone, m13, 2027-01-22, 0d

  section 2.1
  Phân tích dữ liệu :crit, w211, 2026-12-23, 8d
  Tiền xử lý dữ liệu :w212, 2026-12-31, 6d
  Mốc 2.1 :milestone, m21, 2027-01-05, 0d

  section 2.2
  Xây dựng đặc trưng :w221, 2026-12-31, 5d
  Trích xuất đặc trưng :w222, 2027-01-05, 5d
  Mốc 2.2 :milestone, m22, 2027-01-09, 0d

  section 2.3
  Huấn luyện thử :w231, 2027-01-10, 6d
  Đánh giá mô hình sơ bộ :w232, 2027-01-16, 5d
  Mốc 2.3 :milestone, m23, 2027-01-20, 0d

  section 3.1
  Kiến trúc AI :crit, w311, 2026-12-31, 6d
  Thiết kế pipeline :crit, w312, 2027-01-06, 6d
  Mốc 3.1 :milestone, m31, 2027-01-11, 0d

  section 3.2
  Huấn luyện mô hình :crit, w321, 2027-01-12, 8d
  Tinh chỉnh mô hình :w322, 2027-01-21, 8d
  Mốc 3.2 :milestone, m32, 2027-01-28, 0d

  section 3.3
  Đánh giá mô hình :crit, w331, 2027-01-20, 8d
  Tích hợp kết quả :crit, w332, 2027-01-28, 12d
  Kiểm thử mô hình :crit, w333, 2027-02-09, 6d
  Mốc 3.3 :milestone, m33, 2027-02-14, 0d

  section 4.1
  Thiết lập môi trường :w411, 2026-12-23, 4d
  Cấu hình triển khai :w412, 2026-12-27, 3d
  Mốc 4.1 :milestone, m41, 2026-12-29, 0d

  section 4.2
  Xây dựng API :w421, 2027-01-20, 7d
  Tích hợp API :crit, w422, 2027-02-15, 8d
  Mốc 4.2 :milestone, m42, 2027-02-22, 0d

  section 4.3
  Phát triển Web UI :crit, w431, 2027-02-23, 8d
  Tích hợp giao diện :crit, w432, 2027-03-03, 6d
  Mốc 4.3 :milestone, m43, 2027-03-08, 0d

  section 5.1
  Lập kế hoạch kiểm thử :w511, 2027-01-10, 5d
  Thiết kế ca kiểm thử :w512, 2027-01-15, 3d
  Mốc 5.1 :milestone, m51, 2027-01-17, 0d

  section 5.2
  Kiểm thử chức năng :w521, 2027-03-09, 4d
  Kiểm thử hồi quy :crit, w522, 2027-03-09, 6d
  Mốc 5.2 :milestone, m52, 2027-03-14, 0d

  section 5.3
  UAT và sửa lỗi :crit, w531, 2027-03-15, 4d
  Nghiệm thu :crit, w532, 2027-03-19, 6d
  Mốc 5.3 :milestone, m53, 2027-03-24, 0d

  section 6.1
  Tài liệu bàn giao :crit, w611, 2027-03-25, 4d
  Báo cáo tổng kết :w612, 2027-03-06, 3d
  Mốc 6.1 :milestone, m61, 2027-03-28, 0d

  section 6.2
  Vận hành thử :w621, 2027-03-15, 3d
  Bàn giao cuối :crit, w622, 2027-03-29, 3d
  Mốc 6.2 :milestone, m62, 2027-03-31, 0d

  Hạn chót mới 25/05/2027 (CR-02) :milestone, deadline, 2027-05-25, 0d
```

Đã đối chiếu Gantt: `38/38` gói khớp Start và D; `16/16` gói găng có `crit`. Baseline theo khối chuẩn kết thúc `31/03/2027`; khoảng `01/04/2027–25/05/2027` là dự trữ 55 ngày, không xếp công việc mới vào đệm.

## 2. Giả lập nén tiến độ

### 2.1 Trễ 7 ngày

Gói `3.3.2` (Issue #22) bị trễ 7 ngày: `D = 12 + 7 = 19 ngày`, từ ES `38` thành EF mới `57` trước 3.3.3. Chạy lại mạng đầy đủ từ cột Predecessors cho kết quả: `T_dự án = 108 ngày`, kết thúc `07/04/2027`, và đường găng không thay đổi: `1.1.1 → 2.1.1 → 3.1.1 → 3.1.2 → 3.2.1 → 3.3.1 → 3.3.2 → 3.3.3 → 4.2.2 → 4.3.1 → 4.3.2 → 5.2.2 → 5.3.1 → 5.3.2 → 6.1.1 → 6.2.2`.

### 2.2 Fast Tracking

Áp dụng quan hệ `3.3.3 SS+4d` so với `3.3.2` thay cho `FS` trong kịch bản trễ. Đây là Fast Tracking tính trên gói găng: 3.3.3 được bắt đầu 4 ngày sau ES của 3.3.2 thay vì chờ EF. CPM sau Fast Tracking cho `T_dự_án = 93 ngày`, kết thúc `23/03/2027`, rút ngắn `15 ngày` so với kịch bản trễ 108 ngày. Mức rút phụ thuộc cách chồng ngày `+4d`; đổi sang SS+k khác có thể làm đường găng mới.

Rủi ro: kết quả mô hình chưa ổn định có thể buộc kiểm thử/phiên bản mô hình phải làm lại; nếu hợp đồng dữ liệu thay đổi, gói 3.3.3 và 4.2.2 có thể phát sinh rework.

### 2.3 Crashing

Thực hiện Pair Work `3.3.2` giữa Minh và Đạt, hai người tạo quỹ `24 giờ/tuần`, thay quỹ một người `12 giờ/tuần`. Với `E = 13.33 giờ`:

`D_mới = ceil(13.33 / 24 × 7) = ceil(3.89) = 4 ngày`.

Trong kịch bản trễ, rút từ `19` còn `4` ngày, rút `15 ngày`; CPM cho `T_dự_án = 93 ngày`, kết thúc `23/03/2027`. Đạt đang ở mức cận biên theo TH3 cũ (`85.76%` trước cộng đào tạo, `92.01%` sau 26 giờ đào tạo); phần ước tính thêm 2 giờ hướng dẫn Đạt–Minh làm Utilization Đạt tăng xấp xỉ `92.01% → 94.09%` dưới capacity 96 giờ cũ, vẫn dưới 100%. Theo khung 156 ngày, utilization sau đào tạo là `33.03%` và thêm 2 giờ là `33.78%`. Minh `98.96%` theo capacity 96 giờ cũ sau đào tạo và không vượt 100%. Hùng không được chọn làm cặp để tránh dự án thêm tải khi Hùng đã `99.13%` sau đào tạo theo TH3.

Chi phí chuyển giao ước tính `2 giờ`; đây là ước lượng Pair Work, không được cộng vào E gói theo quy ước chung.

### 2.4 Bảng so sánh phương án

| Phương án | Gói găng tác động | Số ngày rút ngắn | Ảnh hưởng Utilization / Chi phí | Rủi ro phát phát sinh (Rework / Đường găng mới) | Quyết định chọn |
| --- | --- | ---: | --- | --- | --- |
| Kịch bản trễ 7 ngày | 3.3.2 | 0 (tăng 7) | Không đổi phân công; không tăng chi phí nhân lực | Đường găng giữ nguyên; nguy cơ kết thúc trễ 7 ngày | Cần theo dõi |
| Fast Tracking SS+4d | 3.3.3 so với 3.3.2 | 15 ngày so với kịch bản trễ | Không thêm effort cố định; chi phí rework/xem xét | Rework mô hình/hợp đồng; có thể tạo đường găng mới | Chọn nếu kết quả mô hình đủ ổn định |
| Crashing Pair Work | 3.3.2 | 15 ngày so với kịch bản trễ | Cặp Đạt–Minh; 2 giờ chuyển giao; không vượt 100% | Phối hợp kém/ lỗi giao tiếp; may sinh gói găng khác | Chọn nếu đủ người và chất lượng review |
| Fast Tracking + Crashing | 3.3.3 và 3.3.2 | 15 ngày so với kịch bản trễ | Chi phí Pair Work 2 giờ cộng rework Fast Tracking | Tích hợp rủi ro kép; cần xem lại CPM và nghiệm thu | Phương án bảo vệ mạnh, chỉ kích hoạt khi cần |

| Kịch bản | T_dự_án trước | T_dự_án sau | Ngày kết thúc | Rút so với trễ 7 ngày |
| --- | ---: | ---: | --- | ---: |
| Baseline | 101 ngày | 101 ngày | 31/03/2027 | — |
| Trễ 7 ngày | 101 ngày | 108 ngày | 07/04/2027 | +7 |
| Fast Tracking SS+4d | 108 ngày | 93 ngày | 23/03/2027 | 15 |
| Crashing 3.3.2 (D=4) | 108 ngày | 93 ngày | 23/03/2027 | 15 |
| Fast Tracking + Crashing | 108 ngày | 93 ngày | 23/03/2027 | 15 |

### 2.5 Câu hỏi tự đánh giá

- **Câu 3 — nén gói ngoài đường găng:** Không đem TF/rút gói ngoài đường găng làm `T_dự_án` thay đổi trước; ưu tiên gói găng vì TF=0. Dành nén ngoài đường găng sau khi CPM xác nhận gói đã tham gia đường găng mới.
- **Câu 4 — TF=4 có vô ích không:** TF=4 chỉ làm gói đó có 4 ngày dự trữ so với 101 ngày, nên không rút trực tiếp T_dự_án khi không thay quan hệ hoặc nguồn lực trên đường găng. TF=4 có giá trị quản trị và tránh trễ lan truyền, không áp dụng nén giả định.
- **Câu 10 — tính lại sau Fast Tracking:** Phải tính lại ES/EF/LS/LF/TF/FF, vì đổi quan hệ FS sang SS có thể làm gói và đường găng sau thay đổi; kết quả kịch bản trên đã chạy lại toàn mạng trước khi công bố số rút.

### 2.6 Kết luận

Baseline `101 ngày` kết thúc `31/03/2027`; trễ 7 ngày làm `108 ngày` nhưng vẫn kết thúc `07/04/2027`, còn trong dự trữ `55 ngày` so với hạn `25/05/2027` theo CR-02. Với Fast Tracking hoặc Crashing, CPM về `93 ngày`, kết thúc `23/03/2027`, bảo vệ thêm đệm dự án. Vì xác suất hoàn thành baseline đã lớn và trễ 7 ngày vẫn nằm trong dự trữ, nén tiến độ là tùy chọn chứ không bắt buộc.

CR-02 gia hạn `56 → 156 ngày` do Hùng soạn trong `04_raci_va_kiem_soat_pham_vi.md`; CR-02 là đề xuất chờ GVHD/nhóm trưởng duyệt nên kết luận đạt hạn là **đạt có điều kiện** cho đến khi được duyệt. Không tự duyệt và không đổi phạm vi.

## 3. Schedule Baseline chốt cuối

| Mã WBS | Issue | Milestone (WBS cấp 2) | Start Date | Target Date | D | Găng? | Deadline Milestone (= Target lớn nhất) | Đạt mốc? |
| --- | ---: | --- | --- | --- | ---: | --- | --- | --- |
| 1.1.1 | #1 | 1.1 | 21/12/2026 | 22/12/2026 | 2 | Có | 26/12/2026 | Có |
| 1.1.2 | #3 | 1.1 | 23/12/2026 | 26/12/2026 | 4 | Không | 26/12/2026 | Có |
| 1.1.3 | #5 | 1.1 | 23/12/2026 | 24/12/2026 | 2 | Không | 26/12/2026 | Có |
| 2.1.1 | #11 | 2.1 | 23/12/2026 | 30/12/2026 | 8 | Có | 05/01/2027 | Có |
| 4.1.1 | #24 | 4.1 | 23/12/2026 | 26/12/2026 | 4 | Không | 29/12/2026 | Có |
| 1.2.1 | #2 | 1.2 | 27/12/2026 | 30/12/2026 | 4 | Không | 12/01/2027 | Có |
| 4.1.2 | #25 | 4.1 | 27/12/2026 | 29/12/2026 | 3 | Không | 29/12/2026 | Có |
| 1.2.2 | #6 | 1.2 | 31/12/2026 | 07/01/2027 | 8 | Không | 12/01/2027 | Có |
| 2.1.2 | #12 | 2.1 | 31/12/2026 | 05/01/2027 | 6 | Không | 05/01/2027 | Có |
| 2.2.1 | #13 | 2.2 | 31/12/2026 | 04/01/2027 | 5 | Không | 09/01/2027 | Có |
| 3.1.1 | #17 | 3.1 | 31/12/2026 | 05/01/2027 | 6 | Có | 11/01/2027 | Có |
| 2.2.2 | #14 | 2.2 | 05/01/2027 | 09/01/2027 | 5 | Không | 09/01/2027 | Có |
| 3.1.2 | #18 | 3.1 | 06/01/2027 | 11/01/2027 | 6 | Có | 11/01/2027 | Có |
| 1.2.3 | #7 | 1.2 | 08/01/2027 | 12/01/2027 | 5 | Không | 12/01/2027 | Có |
| 1.3.1 | #8 | 1.3 | 08/01/2027 | 12/01/2027 | 5 | Không | 22/01/2027 | Có |
| 2.3.1 | #15 | 2.3 | 10/01/2027 | 15/01/2027 | 6 | Không | 20/01/2027 | Có |
| 5.1.1 | #30 | 5.1 | 10/01/2027 | 14/01/2027 | 5 | Không | 17/01/2027 | Có |
| 3.2.1 | #19 | 3.2 | 12/01/2027 | 19/01/2027 | 8 | Có | 28/01/2027 | Có |
| 1.3.2 | #9 | 1.3 | 13/01/2027 | 16/01/2027 | 4 | Không | 22/01/2027 | Có |
| 1.3.3 | #10 | 1.3 | 15/01/2027 | 22/01/2027 | 8 | Không | 22/01/2027 | Có |
| 5.1.2 | #31 | 5.1 | 15/01/2027 | 17/01/2027 | 3 | Không | 17/01/2027 | Có |
| 2.3.2 | #16 | 2.3 | 16/01/2027 | 20/01/2027 | 5 | Không | 20/01/2027 | Có |
| 3.3.1 | #21 | 3.3 | 20/01/2027 | 27/01/2027 | 8 | Có | 14/02/2027 | Có |
| 4.2.1 | #26 | 4.2 | 20/01/2027 | 26/01/2027 | 7 | Không | 22/02/2027 | Có |
| 3.2.2 | #20 | 3.2 | 21/01/2027 | 28/01/2027 | 8 | Không | 28/01/2027 | Có |
| 3.3.2 | #22 | 3.3 | 28/01/2027 | 08/02/2027 | 12 | Có | 14/02/2027 | Có |
| 3.3.3 | #23 | 3.3 | 09/02/2027 | 14/02/2027 | 6 | Có | 14/02/2027 | Có |
| 4.2.2 | #27 | 4.2 | 15/02/2027 | 22/02/2027 | 8 | Có | 22/02/2027 | Có |
| 4.3.1 | #28 | 4.3 | 23/02/2027 | 02/03/2027 | 8 | Có | 08/03/2027 | Có |
| 4.3.2 | #29 | 4.3 | 03/03/2027 | 08/03/2027 | 6 | Có | 08/03/2027 | Có |
| 6.1.2 | #36 | 6.1 | 06/03/2027 | 08/03/2027 | 3 | Không | 28/03/2027 | Có |
| 5.2.1 | #32 | 5.2 | 09/03/2027 | 12/03/2027 | 4 | Không | 14/03/2027 | Có |
| 5.2.2 | #33 | 5.2 | 09/03/2027 | 14/03/2027 | 6 | Có | 14/03/2027 | Có |
| 5.3.1 | #34 | 5.3 | 15/03/2027 | 18/03/2027 | 4 | Có | 24/03/2027 | Có |
| 6.2.1 | #37 | 6.2 | 15/03/2027 | 17/03/2027 | 3 | Không | 31/03/2027 | Có |
| 5.3.2 | #35 | 5.3 | 19/03/2027 | 24/03/2027 | 6 | Có | 24/03/2027 | Có |
| 6.1.1 | #39 | 6.1 | 25/03/2027 | 28/03/2027 | 4 | Có | 28/03/2027 | Có |
| 6.2.2 | #38 | 6.2 | 29/03/2027 | 31/03/2027 | 3 | Có | 31/03/2027 | Có |
| **Tổng / Kết thúc** | — | — | 21/12/2026 | **31/03/2027** | 101 ngày | — | **25/05/2027** | **Có — dự trữ 55 ngày theo CR-02 (chờ duyệt); so với hạn cũ 14/02/2027 thì vượt 45 ngày** |

**Khẳng định S12:** Baseline nằm trong khung cho phép `156 ngày` theo CR-02: kết thúc `31/03/2027`, trước hạn `25/05/2027` 55 ngày. CR-02 đang đề xuất/chờ duyệt; nếu không được duyệt, so với hạn cũ `14/02/2027` baseline chậm 45 ngày và cần Change Request hoặc nén/đổi phạm vi được phê duyệt.

## 4. Ảnh Roadmap

![Roadmap baseline](images/roadmap_baseline.png)

*Ảnh chụp Roadmap View của GitHub Project #3 sau khi đồng bộ Schedule Baseline.*
