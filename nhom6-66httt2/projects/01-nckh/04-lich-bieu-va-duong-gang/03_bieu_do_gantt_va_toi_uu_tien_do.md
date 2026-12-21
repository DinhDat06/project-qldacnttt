# 03. Biểu đồ Gantt và tối ưu tiến độ

> (đã cập nhật theo CR-02: ngày 0 là 01/12/2026, khung 156 ngày, hạn 05/05/2027)

Tài liệu này chốt Schedule Baseline theo bộ số chuẩn mới: dự án kết thúc `10/03/2027` (100 ngày), với hạn chót `05/05/2027` theo CR-02 đang chờ duyệt. Phương án nén chỉ là kịch bản dự phòng, không thay dòng baseline.

## 1. Biểu đồ Gantt chuẩn hóa

```mermaid
gantt
  title Lịch baseline 38 gói WBS
  dateFormat YYYY-MM-DD
  axisFormat %d/%m

  section 1.1
  Khởi tạo phạm vi :crit, w111, 2026-12-01, 2d
  Yêu cầu khởi đầu :w112, 2026-12-03, 4d
  Thu thập yêu cầu :w113, 2026-12-03, 2d

  section 1.2
  Phân tích yêu cầu :w121, 2026-12-07, 4d
  Thiết kế use case :w122, 2026-12-11, 8d
  Kiểm tra yêu cầu :w123, 2026-12-19, 5d

  section 1.3
  Nghiên cứu dữ liệu :w131, 2026-12-19, 5d
  Thẩm định dữ liệu :w132, 2026-12-24, 4d
  Thiết kế tập dữ liệu :w133, 2026-12-26, 8d

  section 2.1
  Phân tích dữ liệu :crit, w211, 2026-12-03, 8d
  Tiền xử lý dữ liệu :w212, 2026-12-11, 6d

  section 2.2
  Xây dựng đặc trưng :w221, 2026-12-11, 5d
  Trích xuất đặc trưng :w222, 2026-12-16, 5d

  section 2.3
  Huấn luyện thử :w231, 2026-12-21, 6d
  Đánh giá mô hình sơ bộ :w232, 2026-12-27, 5d

  section 3.1
  Kiến trúc AI :crit, w311, 2026-12-11, 6d
  Thiết kế pipeline :crit, w312, 2026-12-17, 6d

  section 3.2
  Huấn luyện mô hình :crit, w321, 2026-12-23, 8d
  Tinh chỉnh mô hình :w322, 2027-01-01, 8d

  section 3.3
  Đánh giá mô hình :crit, w331, 2026-12-31, 8d
  Tích hợp kết quả :crit, w332, 2027-01-08, 8d
  Kiểm thử mô hình :crit, w333, 2027-01-16, 6d

  section 4.1
  Thiết lập môi trường :w411, 2026-12-03, 4d
  Cấu hình triển khai :w412, 2026-12-07, 3d

  section 4.2
  Xây dựng API :w421, 2026-12-31, 7d
  Tích hợp API :crit, w422, 2027-01-22, 8d

  section 4.3
  Phát triển Web UI :crit, w431, 2027-01-30, 11d
  Tích hợp giao diện :crit, w432, 2027-02-10, 6d

  section 5.1
  Lập kế hoạch kiểm thử :w511, 2026-12-21, 5d
  Thiết kế ca kiểm thử :w512, 2026-12-26, 3d

  section 5.2
  Kiểm thử chức năng :w521, 2027-02-16, 4d
  Kiểm thử hồi quy :crit, w522, 2027-02-16, 6d

  section 5.3
  UAT và sửa lỗi :crit, w531, 2027-02-22, 4d
  Nghiệm thu :crit, w532, 2027-02-26, 6d

  section 6.1
  Tài liệu bàn giao :crit, w611, 2027-03-04, 4d
  Báo cáo tổng kết :w612, 2027-02-13, 3d

  section 6.2
  Vận hành thử :w621, 2027-02-22, 3d
  Bàn giao cuối :crit, w622, 2027-03-08, 3d

  section Mốc dự án
  Mốc 1 (WBS 1–2) :milestone, m1, 2027-01-02, 0d
  Mốc 2 (WBS 3) :milestone, m2, 2027-01-21, 0d
  Mốc 3 (WBS 4) :milestone, m3, 2027-02-15, 0d
  Mốc 4 (WBS 5–6) :milestone, m4, 2027-03-10, 0d
  Hạn chót mới 05/05/2027 (CR-02) :milestone, deadline, 2027-05-05, 0d
```

Gantt dùng quy ước `Start = ngày 0 + ES`, `Target = ngày 0 + EF − 1`. Đã đối chiếu `38/38` gói với bảng chuẩn; `16/16` gói găng có `crit`. Baseline kết thúc `10/03/2027`; dự trữ đến hạn `05/05/2027` là `56 ngày`, không xếp công việc mới vào đệm.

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

| Mã WBS | Issue | Mốc | Start Date | Target Date | D | Găng? |
| --- | ---: | --- | --- | --- | ---: | --- |
| 1.1.1 | #1 | Mốc 1 | 01/12/2026 | 02/12/2026 | 2 | Có |
| 1.1.2 | #3 | Mốc 1 | 03/12/2026 | 06/12/2026 | 4 | Không |
| 1.1.3 | #5 | Mốc 1 | 03/12/2026 | 04/12/2026 | 2 | Không |
| 1.2.1 | #2 | Mốc 1 | 07/12/2026 | 10/12/2026 | 4 | Không |
| 1.2.2 | #6 | Mốc 1 | 11/12/2026 | 18/12/2026 | 8 | Không |
| 1.2.3 | #7 | Mốc 1 | 19/12/2026 | 23/12/2026 | 5 | Không |
| 1.3.1 | #8 | Mốc 1 | 19/12/2026 | 23/12/2026 | 5 | Không |
| 1.3.2 | #9 | Mốc 1 | 24/12/2026 | 27/12/2026 | 4 | Không |
| 1.3.3 | #10 | Mốc 1 | 26/12/2026 | 02/01/2027 | 8 | Không |
| 2.1.1 | #11 | Mốc 1 | 03/12/2026 | 10/12/2026 | 8 | Có |
| 2.1.2 | #12 | Mốc 1 | 11/12/2026 | 16/12/2026 | 6 | Không |
| 2.2.1 | #13 | Mốc 1 | 11/12/2026 | 15/12/2026 | 5 | Không |
| 2.2.2 | #14 | Mốc 1 | 16/12/2026 | 20/12/2026 | 5 | Không |
| 2.3.1 | #15 | Mốc 1 | 21/12/2026 | 26/12/2026 | 6 | Không |
| 2.3.2 | #16 | Mốc 1 | 27/12/2026 | 31/12/2026 | 5 | Không |
| 3.1.1 | #17 | Mốc 2 | 11/12/2026 | 16/12/2026 | 6 | Có |
| 3.1.2 | #18 | Mốc 2 | 17/12/2026 | 22/12/2026 | 6 | Có |
| 3.2.1 | #19 | Mốc 2 | 23/12/2026 | 30/12/2026 | 8 | Có |
| 3.2.2 | #20 | Mốc 2 | 01/01/2027 | 08/01/2027 | 8 | Không |
| 3.3.1 | #21 | Mốc 2 | 31/12/2026 | 07/01/2027 | 8 | Có |
| 3.3.2 | #22 | Mốc 2 | 08/01/2027 | 15/01/2027 | 8 | Có |
| 3.3.3 | #23 | Mốc 2 | 16/01/2027 | 21/01/2027 | 6 | Có |
| 4.1.1 | #24 | Mốc 3 | 03/12/2026 | 06/12/2026 | 4 | Không |
| 4.1.2 | #25 | Mốc 3 | 07/12/2026 | 09/12/2026 | 3 | Không |
| 4.2.1 | #26 | Mốc 3 | 31/12/2026 | 06/01/2027 | 7 | Không |
| 4.2.2 | #27 | Mốc 3 | 22/01/2027 | 29/01/2027 | 8 | Có |
| 4.3.1 | #28 | Mốc 3 | 30/01/2027 | 09/02/2027 | 11 | Có |
| 4.3.2 | #29 | Mốc 3 | 10/02/2027 | 15/02/2027 | 6 | Có |
| 5.1.1 | #30 | Mốc 4 | 21/12/2026 | 25/12/2026 | 5 | Không |
| 5.1.2 | #31 | Mốc 4 | 26/12/2026 | 28/12/2026 | 3 | Không |
| 5.2.1 | #32 | Mốc 4 | 16/02/2027 | 19/02/2027 | 4 | Không |
| 5.2.2 | #33 | Mốc 4 | 16/02/2027 | 21/02/2027 | 6 | Có |
| 5.3.1 | #34 | Mốc 4 | 22/02/2027 | 25/02/2027 | 4 | Có |
| 5.3.2 | #35 | Mốc 4 | 26/02/2027 | 03/03/2027 | 6 | Có |
| 6.1.1 | #39 | Mốc 4 | 04/03/2027 | 07/03/2027 | 4 | Có |
| 6.1.2 | #36 | Mốc 4 | 13/02/2027 | 15/02/2027 | 3 | Không |
| 6.2.1 | #37 | Mốc 4 | 22/02/2027 | 24/02/2027 | 3 | Không |
| 6.2.2 | #38 | Mốc 4 | 08/03/2027 | 10/03/2027 | 3 | Có |
| **Tổng / Kết thúc** | — | — | 01/12/2026 | **10/03/2027** | **100 ngày** | **16 gói găng; dự trữ 56 ngày đến 05/05/2027 (CR-02 chờ duyệt)** |

**Bốn mốc:** Mốc 1 (WBS 1–2) `02/01/2027`; Mốc 2 (WBS 3) `21/01/2027`; Mốc 3 (WBS 4) `15/02/2027`; Mốc 4 (WBS 5–6) `10/03/2027`. Hạn gốc của học phần `14/02/2027` cách ngày 0 `76 ngày`; nếu CR-02 không được duyệt, baseline chậm 24 ngày so với hạn gốc và cần Change Request hoặc phương án được phê duyệt.

## 4. Ảnh Roadmap

![Roadmap baseline](images/roadmap_baseline.png)

*Ảnh Roadmap cần được cập nhật sau khi đồng bộ Schedule Baseline mới lên GitHub Project #3.*
