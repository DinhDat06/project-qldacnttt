# 03. Biểu đồ Gantt và tối ưu tiến độ

> (đã cập nhật theo CR-02: ngày 0 là 01/12/2026, khung 156 ngày, hạn 05/05/2027)

Tài liệu này chốt Schedule Baseline theo bộ số chuẩn mới: dự án kết thúc `10/03/2027` (100 ngày), với hạn chót `05/05/2027` theo CR-02 đang chờ duyệt. Phương án nén chỉ là kịch bản dự phòng, không thay dòng baseline.

## 1. Biểu đồ Gantt chuẩn hóa

```mermaid
gantt
  title Lịch baseline 38 gói WBS (ngày 0 = 01/12/2026)
  dateFormat YYYY-MM-DD
  axisFormat %d/%m

  section 1.1 Khởi tạo dự án và tổ chức nhóm
  1.1.1 Lập nhánh nhóm và danh sách phân công :crit, w111, 2026-12-01, 2d
  1.1.2 Tổng quan và mục tiêu SMART :w112, 2026-12-03, 4d
  1.1.3 Phân tích các bên liên quan :w113, 2026-12-03, 2d
  Milestone WBS 1.1 :milestone, ms11, 2026-12-06, 0d

  section 1.2 Hoạch định và kiểm soát phạm vi
  1.2.1 Tuyên bố phạm vi dự án :w121, 2026-12-07, 4d
  1.2.2 Cây WBS và Từ điển WBS :w122, 2026-12-11, 8d
  1.2.3 Ma trận RACI và kiểm soát thay đổi :w123, 2026-12-19, 5d
  Milestone WBS 1.2 :milestone, ms12, 2026-12-23, 0d

  section 1.3 Quản lý tiến độ, rủi ro và điều phối
  1.3.1 Kế hoạch tiến độ và phân bổ công việc :w131, 2026-12-19, 5d
  1.3.2 Nhận diện và theo dõi rủi ro :w132, 2026-12-24, 4d
  1.3.3 Họp nhóm và báo cáo GVHD :w133, 2026-12-26, 8d
  Milestone WBS 1.3 :milestone, ms13, 2027-01-02, 0d

  section 2.1 Khảo sát bài toán và nghiên cứu AI
  2.1.1 Khảo sát bài toán Phishing :crit, w211, 2026-12-03, 8d
  2.1.2 Lựa chọn thuật toán AI :w212, 2026-12-11, 6d
  Milestone WBS 2.1 :milestone, ms21, 2026-12-16, 0d

  section 2.2 Phân tích yêu cầu và ràng buộc
  2.2.1 Đặc tả yêu cầu chức năng :w221, 2026-12-11, 5d
  2.2.2 Yêu cầu phi chức năng và an toàn :w222, 2026-12-16, 5d
  Milestone WBS 2.2 :milestone, ms22, 2026-12-20, 0d

  section 2.3 Thiết kế kiến trúc nguyên mẫu
  2.3.1 Thiết kế kiến trúc tổng thể :w231, 2026-12-21, 6d
  2.3.2 Thiết kế luồng dữ liệu và xử lý lỗi :w232, 2026-12-27, 5d
  Milestone WBS 2.3 :milestone, ms23, 2026-12-31, 0d

  section 3.1 Thu thập và chuẩn bị bộ dữ liệu
  3.1.1 Thu thập dữ liệu URL có nhãn :crit, w311, 2026-12-11, 6d
  3.1.2 Làm sạch và chia tập dữ liệu :crit, w312, 2026-12-17, 6d
  Milestone WBS 3.1 :milestone, ms31, 2026-12-22, 0d

  section 3.2 Phân tích và trích xuất đặc trưng
  3.2.1 Trích xuất đặc trưng URL :crit, w321, 2026-12-23, 8d
  3.2.2 Trích xuất thông tin website (fallback) :w322, 2027-01-01, 8d
  Milestone WBS 3.2 :milestone, ms32, 2027-01-08, 0d

  section 3.3 Huấn luyện và đánh giá mô hình AI
  3.3.1 Huấn luyện mô hình cơ sở :crit, w331, 2026-12-31, 8d
  3.3.2 So sánh các mô hình bổ sung :crit, w332, 2027-01-08, 8d
  3.3.3 Đánh giá và đóng gói mô hình :crit, w333, 2027-01-16, 6d
  Milestone WBS 3.3 :milestone, ms33, 2027-01-21, 0d

  section 4.1 Thiết lập môi trường và cấu trúc mã nguồn
  4.1.1 Chuẩn bị môi trường và thư viện :w411, 2026-12-03, 4d
  4.1.2 Cấu trúc mã nguồn và quy chuẩn Git :w412, 2026-12-07, 3d
  Milestone WBS 4.1 :milestone, ms41, 2026-12-09, 0d

  section 4.2 Xây dựng thành phần xử lý và dự đoán
  4.2.1 Tiếp nhận và kiểm tra URL :w421, 2026-12-31, 7d
  4.2.2 Tích hợp mô hình và API FastAPI :crit, w422, 2027-01-22, 8d
  Milestone WBS 4.2 :milestone, ms42, 2027-01-29, 0d

  section 4.3 Xây dựng giao diện minh họa
  4.3.1 Giao diện web minh họa :crit, w431, 2027-01-30, 11d
  4.3.2 Tích hợp luồng đầu-cuối :crit, w432, 2027-02-10, 6d
  Milestone WBS 4.3 :milestone, ms43, 2027-02-15, 0d

  section 5.1 Lập kế hoạch và bộ kịch bản kiểm thử
  5.1.1 Kế hoạch kiểm thử :w511, 2026-12-21, 5d
  5.1.2 Bộ kịch bản kiểm thử :w512, 2026-12-26, 3d
  Milestone WBS 5.1 :milestone, ms51, 2026-12-28, 0d

  section 5.2 Thực thi kiểm thử hệ thống
  5.2.1 Kiểm thử chức năng :w521, 2027-02-16, 4d
  5.2.2 Đo hiệu năng và chỉ số mô hình :crit, w522, 2027-02-16, 6d
  Milestone WBS 5.2 :milestone, ms52, 2027-02-21, 0d

  section 5.3 Xử lý lỗi và nghiệm thu phạm vi
  5.3.1 Sửa lỗi và kiểm thử lại :crit, w531, 2027-02-22, 4d
  5.3.2 Báo cáo kiểm thử và đánh giá :crit, w532, 2027-02-26, 6d
  Milestone WBS 5.3 :milestone, ms53, 2027-03-03, 0d

  section 6.1 Hoàn thiện tài liệu
  6.1.1 Báo cáo tổng kết dự án :crit, w611, 2027-03-04, 4d
  6.1.2 Hướng dẫn cài đặt và sử dụng :w612, 2027-02-13, 3d
  Milestone WBS 6.1 :milestone, ms61, 2027-03-07, 0d

  section 6.2 Trình diễn và bàn giao
  6.2.1 Slide và kịch bản trình diễn :w621, 2027-02-22, 3d
  6.2.2 Rà soát và nộp Pull Request :crit, w622, 2027-03-08, 3d
  Milestone WBS 6.2 :milestone, ms62, 2027-03-10, 0d
  section Mốc dự án
  Mốc 1 (WBS 1–2) :milestone, m1, 2027-01-02, 0d
  Mốc 2 (WBS 3) :milestone, m2, 2027-01-21, 0d
  Mốc 3 (WBS 4) :milestone, m3, 2027-02-15, 0d
  Mốc 4 (WBS 5–6) :milestone, m4, 2027-03-10, 0d
  Hạn chót mới 05/05/2027 (CR-02) :milestone, deadline, 2027-05-05, 0d
```

Gantt dùng quy ước `Start = ngày 0 + ES`, `Target = ngày 0 + EF − 1`. Tên gói lấy theo WBS; mỗi nhóm WBS cấp 2 có một mốc Milestone đúng Due Date trên GitHub. Đã đối chiếu `38/38` gói với bảng CPM; `16/16` gói găng có `crit`. Baseline kết thúc `10/03/2027`; dự trữ đến hạn `05/05/2027` là `56 ngày`, không xếp công việc mới vào đệm.

## 2. Giả lập nén tiến độ

### 2.1 Trễ 7 ngày

Gói `3.3.2` (Issue #22) bị trễ 7 ngày: `D = 8 + 7 = 15 ngày`, từ ES `38` thành EF `53` trước `3.3.3`. Chạy lại mạng đầy đủ với `D(4.3.1) = 11` cho kết quả `T_dự án = 107 ngày`, kết thúc `17/03/2027`. Đường găng vẫn là `1.1.1 → 2.1.1 → 3.1.1 → 3.1.2 → 3.2.1 → 3.3.1 → 3.3.2 → 3.3.3 → 4.2.2 → 4.3.1 → 4.3.2 → 5.2.2 → 5.3.1 → 5.3.2 → 6.1.1 → 6.2.2`.

### 2.2 Fast Tracking

Áp dụng đồng thời `3.3.3 SS+4d` và `3.3.3 FF+1d` so với `3.3.2`, thay cho quan hệ `FS`. Ràng buộc SS đặt ES của `3.3.3` không sớm hơn `38 + 4 = 42`; ràng buộc FF đặt EF không sớm hơn EF của `3.3.2 + 1 = 54`, nên ES của `3.3.3` thành `48` và EF thành `54`. Chạy lại CPM cho `T_dự_án = 102 ngày`, kết thúc `12/03/2027`, rút ngắn `5 ngày` so với kịch bản trễ 107 ngày. Ràng buộc FF+1d giữ thứ tự hoàn tất hợp lý; Fast Tracking chỉ chồng một phần công việc, không cho phép gói kiểm thử kết thúc trước gói so sánh mô hình.

Rủi ro: kết quả mô hình chưa ổn định có thể buộc kiểm thử/phiên bản mô hình phải làm lại; nếu hợp đồng dữ liệu thay đổi, gói 3.3.3 và 4.2.2 có thể phát sinh rework.

### 2.3 Crashing

Thực hiện Pair Work `3.3.2` giữa Minh và Đạt, hai người tạo quỹ `24 giờ/tuần`, thay quỹ một người `12 giờ/tuần`. Với `E = 13.33 giờ`:

`D_mới = ceil(13.33 / 24 × 7) = ceil(3.89) = 4 ngày`.

Mức nén tối đa giả định toàn bộ `13.33 giờ` effort của `3.3.2` vẫn còn tại thời điểm áp dụng Pair Work và hai người có thể cùng dành `24 giờ/tuần`; khi đó tính lại toàn bộ D từ `E` cho kết quả `ceil(13.33 / 24 × 7) = 4 ngày`. Trong kịch bản trễ, D giảm từ `15` xuống `4` ngày, tức giả định nén xóa cả 7 ngày trễ và thêm 4 ngày so với baseline; CPM là `96 ngày`, kết thúc `06/03/2027` (rút tối đa `11 ngày` so với kịch bản trễ). Đây là **cận trên lý thuyết**, không phải dự báo nếu công việc đã thực hiện một phần. Nếu 7 ngày trễ đã xảy ra hoặc đã có tiến độ thực tế, phải ước lượng effort còn lại rồi tính lại duration/CPM; không được áp dụng `D=4` mặc định. Chưa tính 2 giờ chuyển giao vào E; Pair Work và tải nguồn lực cần PM xác nhận trước khi áp dụng.

Chi phí chuyển giao ước tính `2 giờ`; đây là ước lượng Pair Work, không được cộng vào E gói theo quy ước chung.

### 2.4 Bảng so sánh phương án

| Phương án | Gói găng tác động | Số ngày rút ngắn | Ảnh hưởng Utilization / Chi phí | Rủi ro phát sinh (Rework / Đường găng mới) | Quyết định chọn |
| --- | --- | ---: | --- | --- | --- |
| Kịch bản trễ 7 ngày | 3.3.2 | 0 (tăng 7) | Không đổi phân công; không tăng chi phí nhân lực | Đường găng giữ nguyên; nguy cơ kết thúc trễ 7 ngày | Cần theo dõi |
| Fast Tracking SS+4d, FF+1d | 3.3.3 so với 3.3.2 | 5 ngày so với kịch bản trễ | Không thêm effort cố định; chi phí rework/xem xét | Rework mô hình/hợp đồng; có thể tạo đường găng mới | Chọn nếu kết quả mô hình đủ ổn định |
| Crashing Pair Work (cận trên) | 3.3.2 | Tối đa 11 ngày so với kịch bản trễ | Cặp Đạt–Minh; 2 giờ chuyển giao; tải cần xác nhận | Cần toàn bộ E còn lại; thực tế có thể giảm ít hơn | Chỉ dùng để tham khảo mức tối đa |
| Fast Tracking + Crashing (cận trên) | 3.3.3 và 3.3.2 | Tối đa 11 ngày so với kịch bản trễ | Pair Work 2 giờ cộng rework; giả định toàn bộ E còn lại | Tích hợp rủi ro kép; phải kiểm tra lại CPM thực tế | Chỉ kích hoạt sau xác nhận effort còn lại |

| Kịch bản | T_dự_án trước | T_dự_án sau | Ngày kết thúc | Rút so với trễ 7 ngày |
| --- | ---: | ---: | --- | ---: |
| Baseline | 100 ngày | 100 ngày | 10/03/2027 | — |
| Trễ 7 ngày | 100 ngày | 107 ngày | 17/03/2027 | +7 |
| Fast Tracking SS+4d, FF+1d | 107 ngày | 102 ngày | 12/03/2027 | 5 |
| Crashing 3.3.2 (D=4, cận trên) | 107 ngày | 96 ngày | 06/03/2027 | Tối đa 11 |
| Fast Tracking + Crashing (cận trên) | 107 ngày | 96 ngày | 06/03/2027 | Tối đa 11 |

### 2.5 Câu hỏi tự đánh giá

- **Câu 3 — nén gói ngoài đường găng:** Không đem TF/rút gói ngoài đường găng làm `T_dự_án` thay đổi trước; ưu tiên gói găng vì TF=0. Dành nén ngoài đường găng sau khi CPM xác nhận gói đã tham gia đường găng mới.
- **Câu 4 — TF=2 có vô ích không:** Gói gần găng `5.2.1` có TF=2; rút gói này không làm `T_dự_án` thay đổi nếu không tác động chuỗi găng. TF có giá trị quản trị và tránh trễ lan truyền, không áp dụng nén giả định.
- **Câu 10 — tính lại sau Fast Tracking:** Phải tính lại ES/EF/LS/LF/TF/FF, vì đổi quan hệ FS sang SS/FF có thể làm gói và đường găng sau thay đổi; kịch bản trên giữ cả SS+4d và FF+1d rồi chạy lại toàn mạng.

### 2.6 Kết luận

Baseline `100 ngày` kết thúc `10/03/2027`; trễ 7 ngày làm `107 ngày`, kết thúc `17/03/2027`, vẫn nằm trong dự trữ `56 ngày` so với hạn `05/05/2027` theo CR-02. Fast Tracking có ràng buộc SS+4d và FF+1d cho `102 ngày`, kết thúc `12/03/2027` (rút 5 ngày). Crashing có thể đạt tối đa `96 ngày`, kết thúc `06/03/2027`, chỉ khi toàn bộ effort gói còn lại để Pair Work; nếu công việc đã tiến hành, cần tính lại từ effort thực còn lại. Nén tiến độ là tùy chọn chứ không bắt buộc.

CR-02 đề xuất khung `156 ngày` thay cho hạn gốc `14/02/2027` (`76 ngày` từ 01/12/2026); hạn đề xuất là `05/05/2027`. CR-02 đang chờ GVHD/nhóm trưởng duyệt nên kết luận đạt hạn là **đạt có điều kiện** cho đến khi được duyệt. Không tự duyệt và không đổi phạm vi.

## 3. Schedule Baseline chốt cuối

| Mã WBS | Issue | Mốc | Milestone GitHub (Due Date) | Start Date | Target Date | D | Găng? |
| --- | ---: | --- | --- | --- | --- | ---: | --- |
| 1.1.1 | #1 | Mốc 1 | WBS 1.1 (06/12/2026) | 01/12/2026 | 02/12/2026 | 2 | Có |
| 1.1.2 | #3 | Mốc 1 | WBS 1.1 (06/12/2026) | 03/12/2026 | 06/12/2026 | 4 | Không |
| 1.1.3 | #5 | Mốc 1 | WBS 1.1 (06/12/2026) | 03/12/2026 | 04/12/2026 | 2 | Không |
| 1.2.1 | #2 | Mốc 1 | WBS 1.2 (23/12/2026) | 07/12/2026 | 10/12/2026 | 4 | Không |
| 1.2.2 | #6 | Mốc 1 | WBS 1.2 (23/12/2026) | 11/12/2026 | 18/12/2026 | 8 | Không |
| 1.2.3 | #7 | Mốc 1 | WBS 1.2 (23/12/2026) | 19/12/2026 | 23/12/2026 | 5 | Không |
| 1.3.1 | #8 | Mốc 1 | WBS 1.3 (02/01/2027) | 19/12/2026 | 23/12/2026 | 5 | Không |
| 1.3.2 | #9 | Mốc 1 | WBS 1.3 (02/01/2027) | 24/12/2026 | 27/12/2026 | 4 | Không |
| 1.3.3 | #10 | Mốc 1 | WBS 1.3 (02/01/2027) | 26/12/2026 | 02/01/2027 | 8 | Không |
| 2.1.1 | #11 | Mốc 1 | WBS 2.1 (16/12/2026) | 03/12/2026 | 10/12/2026 | 8 | Có |
| 2.1.2 | #12 | Mốc 1 | WBS 2.1 (16/12/2026) | 11/12/2026 | 16/12/2026 | 6 | Không |
| 2.2.1 | #13 | Mốc 1 | WBS 2.2 (20/12/2026) | 11/12/2026 | 15/12/2026 | 5 | Không |
| 2.2.2 | #14 | Mốc 1 | WBS 2.2 (20/12/2026) | 16/12/2026 | 20/12/2026 | 5 | Không |
| 2.3.1 | #15 | Mốc 1 | WBS 2.3 (31/12/2026) | 21/12/2026 | 26/12/2026 | 6 | Không |
| 2.3.2 | #16 | Mốc 1 | WBS 2.3 (31/12/2026) | 27/12/2026 | 31/12/2026 | 5 | Không |
| 3.1.1 | #17 | Mốc 2 | WBS 3.1 (22/12/2026) | 11/12/2026 | 16/12/2026 | 6 | Có |
| 3.1.2 | #18 | Mốc 2 | WBS 3.1 (22/12/2026) | 17/12/2026 | 22/12/2026 | 6 | Có |
| 3.2.1 | #19 | Mốc 2 | WBS 3.2 (08/01/2027) | 23/12/2026 | 30/12/2026 | 8 | Có |
| 3.2.2 | #20 | Mốc 2 | WBS 3.2 (08/01/2027) | 01/01/2027 | 08/01/2027 | 8 | Không |
| 3.3.1 | #21 | Mốc 2 | WBS 3.3 (21/01/2027) | 31/12/2026 | 07/01/2027 | 8 | Có |
| 3.3.2 | #22 | Mốc 2 | WBS 3.3 (21/01/2027) | 08/01/2027 | 15/01/2027 | 8 | Có |
| 3.3.3 | #23 | Mốc 2 | WBS 3.3 (21/01/2027) | 16/01/2027 | 21/01/2027 | 6 | Có |
| 4.1.1 | #24 | Mốc 3 | WBS 4.1 (09/12/2026) | 03/12/2026 | 06/12/2026 | 4 | Không |
| 4.1.2 | #25 | Mốc 3 | WBS 4.1 (09/12/2026) | 07/12/2026 | 09/12/2026 | 3 | Không |
| 4.2.1 | #26 | Mốc 3 | WBS 4.2 (29/01/2027) | 31/12/2026 | 06/01/2027 | 7 | Không |
| 4.2.2 | #27 | Mốc 3 | WBS 4.2 (29/01/2027) | 22/01/2027 | 29/01/2027 | 8 | Có |
| 4.3.1 | #28 | Mốc 3 | WBS 4.3 (15/02/2027) | 30/01/2027 | 09/02/2027 | 11 | Có |
| 4.3.2 | #29 | Mốc 3 | WBS 4.3 (15/02/2027) | 10/02/2027 | 15/02/2027 | 6 | Có |
| 5.1.1 | #30 | Mốc 4 | WBS 5.1 (28/12/2026) | 21/12/2026 | 25/12/2026 | 5 | Không |
| 5.1.2 | #31 | Mốc 4 | WBS 5.1 (28/12/2026) | 26/12/2026 | 28/12/2026 | 3 | Không |
| 5.2.1 | #32 | Mốc 4 | WBS 5.2 (21/02/2027) | 16/02/2027 | 19/02/2027 | 4 | Không |
| 5.2.2 | #33 | Mốc 4 | WBS 5.2 (21/02/2027) | 16/02/2027 | 21/02/2027 | 6 | Có |
| 5.3.1 | #34 | Mốc 4 | WBS 5.3 (03/03/2027) | 22/02/2027 | 25/02/2027 | 4 | Có |
| 5.3.2 | #35 | Mốc 4 | WBS 5.3 (03/03/2027) | 26/02/2027 | 03/03/2027 | 6 | Có |
| 6.1.1 | #39 | Mốc 4 | WBS 6.1 (07/03/2027) | 04/03/2027 | 07/03/2027 | 4 | Có |
| 6.1.2 | #36 | Mốc 4 | WBS 6.1 (07/03/2027) | 13/02/2027 | 15/02/2027 | 3 | Không |
| 6.2.1 | #37 | Mốc 4 | WBS 6.2 (10/03/2027) | 22/02/2027 | 24/02/2027 | 3 | Không |
| 6.2.2 | #38 | Mốc 4 | WBS 6.2 (10/03/2027) | 08/03/2027 | 10/03/2027 | 3 | Có |
| **Tổng / Kết thúc** | — | — | — | 01/12/2026 | **10/03/2027** | **100 ngày** | **16 gói găng; dự trữ 56 ngày đến 05/05/2027 (CR-02 chờ duyệt)** |

**Bốn mốc:** Mốc 1 (WBS 1–2) `02/01/2027`; Mốc 2 (WBS 3) `21/01/2027`; Mốc 3 (WBS 4) `15/02/2027`; Mốc 4 (WBS 5–6) `10/03/2027`. Hạn gốc của học phần `14/02/2027` cách ngày 0 `76 ngày`; nếu CR-02 không được duyệt, baseline chậm 24 ngày so với hạn gốc và cần Change Request hoặc phương án được phê duyệt.

## 4. Ảnh Roadmap

![Roadmap baseline](images/roadmap_baseline.png)

*Ảnh chụp ngày 21/12/2026, sau khi đồng bộ Schedule Baseline lên GitHub Project #3. Đối chiếu lại trên Project ngày 28/12/2026: Estimate, Start Date và Target Date của 38/38 Issue vẫn khớp bảng trên.*
