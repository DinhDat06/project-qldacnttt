# 03. Đánh Giá Và Cân Bằng Nguồn Lực

## 1. Cơ sở đánh giá

- **Dự án:** Ứng dụng AI phát hiện URL và website lừa đảo (Phishing), nhóm `nhom6-66httt2`.
- **Thời lượng baseline:** 8 tuần; nhóm thống nhất tạm dùng **16 giờ rảnh/người/tuần** sau khi trừ lịch học/thi; từng thành viên cần xác nhận lại lịch thực tế. Focus Factor `0.75`.
- **Capacity mỗi người:** `8 × 16 × 0.75 = 96 giờ`, tương đương **12 giờ hữu dụng/người/tuần**; tổng capacity nhóm là `384 giờ`.
- **Demand:** tổng E Bottom-Up của 38 gói WBS cấp 3 là `346.00 giờ`, chưa gồm Contingency Reserve 15% (`51.90 giờ`). Demand kế hoạch gồm dự phòng là `397.90 giờ`.
- **Nguồn đối chiếu:** [Bảng PERT WBS](./02_bang_uoc_luong_pert_wbs.md), [Cơ cấu và năng lực nguồn lực](./01_co_cau_va_nang_luc_nguon_luc.md), [Tuyên bố phạm vi](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [Bảng ánh xạ WBS-Issues](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

---

## 2. Capacity và Demand trước cân bằng

Demand dưới đây phân bổ E theo phân công trước Resource Smoothing. Với gói có nhiều người phụ trách, E của gói được chia đều giữa các tên để không đếm trùng tổng effort. Đây là cách phân bổ phân tích; E là effort toàn gói, không phải estimate đã nhập trên Project.

| Thành viên | Vai trò | Available Hours | E được giao trước cân bằng | Utilization | Trạng thái |
| --- | --- | ---: | ---: | ---: | --- |
| Nguyễn Đình Đạt (`DinhDat06`) | PM | 96 | 63.33 | 65.97% | Tối ưu |
| Khuất Duy Sơn (`SonKhuat080706`) | BA | 96 | 70.16 | 73.08% | Tối ưu |
| Chu Văn Minh (`minhhihi01`) | Dev/AI | 96 | 178.67 | 186.11% | **Quá tải** |
| Đỗ Mạnh Hùng (`glitchez1761`) | QA/PMO | 96 | 33.83 | 35.24% | Dư tải |
| **Tổng nhóm** | | **384** | **345.99\*** | **90.10%\*** | **Cần cân bằng tải (Minh > 100%)** |

`Utilization = E được giao / Available Hours × 100%`. Mức `35.24%` thuộc Dư tải (`< 60%`); `65.97%` và `73.08%` thuộc Tối ưu (`60%–85%`); `186.11%` thuộc Quá tải (`> 100%`). Tổng từng người có thể lệch `0.01 giờ` so với `346.00` do cộng các E đã làm tròn hai chữ số trong bảng PERT.

| Kiểm tra giới hạn | Kết quả |
| --- | ---: |
| Capacity nhóm trong 8 tuần (`12 giờ hữu dụng/tuần/người`, sau Focus Factor) | 384.00 giờ |
| Demand E trước dự phòng | 346.00 giờ |
| Chênh lệch capacity trước dự phòng | **+38.00 giờ (Đủ tải)** |
| Demand gồm dự phòng 15% | 397.90 giờ |
| Capacity còn lại sau E baseline | 38.00 giờ |
| Phần dự phòng 15% chưa có capacity bao phủ nếu dùng hết | 13.90 giờ |

---

## 3. Phương án cân bằng tải (Resource Smoothing) và bảng Sau cân bằng

Để xử lý tình trạng quá tải của **Chu Văn Minh (`186.11%`)** và dư tải của **Đỗ Mạnh Hùng (`35.24%`)**, tài liệu ghi nhận phương án **Resource Smoothing đề xuất** — điều chuyển một số gói WBS từ `minhhihi01` sang `glitchez1761`, `DinhDat06` và `SonKhuat080706`, giữ nguyên Acceptance Criteria và Out-of-Scope. Mức quá tải của Minh là kết quả ước lượng trước cân bằng: `178.67 giờ / 96 giờ = 186.11%`; nguyên nhân là phần lớn gói kỹ thuật đang dồn vào cùng một người, gồm WBS, thu thập/làm sạch dữ liệu, trích xuất đặc trưng, huấn luyện/đánh giá mô hình và API/tích hợp. Đây không phải số giờ thực tế đã làm. Phương án mới được phản ánh trong cột người phụ trách của PERT nhưng **đang chờ PM duyệt và chưa được xác nhận là đã cập nhật trên GitHub Project**.

- **Chuyển sang Đỗ Mạnh Hùng (`glitchez1761`) (`+50.33 giờ`):** `#24` (`4.1.1`: `6.33h`), `#25` (`4.1.2`: `4.50h`), `#18` (`3.1.2`: `9.00h`), `#23` (`3.3.3`: `9.00h`), `#16` (`2.3.2`: `8.33h`), `#29` (`4.3.2`: `9.00h`), `#31` (`5.1.2`: `+4.17h`).
- **Chuyển sang Nguyễn Đình Đạt (`DinhDat06`) (`+19.00 giờ`):** `#12` (`2.1.2`: `8.67h`), `#26` (`4.2.1`: `10.33h`).
- **Chuyển sang Khuất Duy Sơn (`SonKhuat080706`) (`+17.34 giờ`):** `#15` (`2.3.1`: `8.67h`), `#17` (`3.1.1`: `8.67h`).
- **Chu Văn Minh (`minhhihi01`) giữ lại phần lõi AI & API (`92.00 giờ`):** `#6` (`1.2.2`), `#19` (`3.2.1`), `#20` (`3.2.2`), `#21` (`3.3.1`), `#22` (`3.3.2`), `#27` (`4.2.2`).

### Bảng so sánh Trước – Sau cân bằng

Phân công trước đây khớp với PERT trước khi thay đổi; phân công “sau” là kế hoạch tính toán. E của các gói có nhiều người phụ trách được chia đều giữa assignees để tổng E không bị đếm trùng. Đây là giả định phân bổ cần nhóm duyệt.

| Thành viên | Vai trò | Available Hours | E trước (giờ) | Utilization trước | **E sau cân bằng (giờ)** | **Utilization sau** | **Giờ điều chuyển (giờ)** | **Cách xử lý** | **Ngày thay đổi** | Trạng thái sau |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| Nguyễn Đình Đạt (`DinhDat06`) | PM | 96 | 63.33 | 65.97% | **82.33** | **85.76%** | **+19.00** | Resource Smoothing | 14/12/2026 | Cận biên (Đạt ≤ 100%) |
| Khuất Duy Sơn (`SonKhuat080706`) | BA | 96 | 70.16 | 73.08% | **87.50** | **91.15%** | **+17.34** | Resource Smoothing | 14/12/2026 | Cận biên (Đạt ≤ 100%) |
| Chu Văn Minh (`minhhihi01`) | Dev/AI | 96 | 178.67 | 186.11% | **92.00** | **95.83%** | **-86.67** | Resource Smoothing | 14/12/2026 | Cận biên (Đạt ≤ 100%) |
| Đỗ Mạnh Hùng (`glitchez1761`) | QA/PMO | 96 | 33.83 | 35.24% | **84.16** | **87.67%** | **+50.33** | Resource Smoothing | 14/12/2026 | Cận biên (Đạt ≤ 100%) |
| **Tổng nhóm** | | **384** | **345.99\*** | **90.10%\*** | **345.99\*** | **90.10%\*** | **0.00** | **Resource Smoothing** | **14/12/2026** | **Đề xuất; chờ PM duyệt** |

> **Kết quả tính toán:** Với E baseline chưa gồm dự phòng, không thành viên nào vượt 100%; mức cao nhất `95.83%`, thấp nhất `85.76%`, chênh lệch **10.07 điểm phần trăm** (đạt khuyến nghị `≤ 20` điểm). Đây chưa phải xác nhận phân công thực tế vì RACI và Project assignees còn phải đồng bộ.

### Mức tải khi cộng 26 giờ đào tạo/Pair Work

Giờ đào tạo và mentor lấy theo kế hoạch tại Mục 3.2 của [file 01](./01_co_cau_va_nang_luc_nguon_luc.md); đây là effort dự kiến, chưa phải timesheet.

| Thành viên | E sau cân bằng (giờ) | Giờ đào tạo/Pair Work | Tổng effort (giờ) | Available Hours | Utilization sau đào tạo |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nguyễn Đình Đạt (`DinhDat06`) | 82.33 | 6 | 88.33 | 96 | **92.01%** |
| Khuất Duy Sơn (`SonKhuat080706`) | 87.50 | 6 | 93.50 | 96 | **97.40%** |
| Chu Văn Minh (`minhhihi01`) | 92.00 | 3 | 95.00 | 96 | **98.96%** |
| Đỗ Mạnh Hùng (`glitchez1761`) | 84.16 | 11 | 95.16 | 96 | **99.13%** |
| **Tổng nhóm** | **345.99** | **26** | **371.99** | **384** | **96.87%** |

**Điều kiện trước khi áp dụng:** Có **16 mã WBS** được đề xuất đồng bộ người `R` với cột Người phụ trách trong [bảng PERT](./02_bang_uoc_luong_pert_wbs.md); thay đổi RACI đã ghi vào Change Log và đang chờ PM duyệt. Chỉ sau khi được duyệt mới đổi Assignee/Estimate và ngày trên Project. Không coi danh sách điều chuyển bên trên là thay đổi đã được thực thi. Dự phòng `51.90 giờ` là buffer riêng; nếu dùng hết, tổng effort `397.90 giờ` vượt capacity nhóm `384 giờ` `13.90 giờ`, nên cần tăng capacity hoặc điều chỉnh lịch được duyệt, không thể ghi là đã nằm trong capacity.

### 3.1. Resource Leveling — đề xuất lịch 38 Issue

Theo GitHub, các Issue WBS là `#1–#3` và `#5–#39` (38 Issue); `#4` là CR-01, không thuộc WBS. Issue `#19` đã đóng ngày `18/12/2026`. PERT E của `#19–#22` là `12.67 + 13.33 + 12.67 + 13.33 = 52.00 giờ`; đây là effort ước lượng, không phải giờ đã ghi nhận. Mô tả GitHub hiện dồn các ngày dự kiến của nhóm việc này vào khoảng `14–21/12/2026`, trong khi giới hạn lập lịch là `12 giờ/người/tuần`. Đề xuất dưới đây dời các việc phụ thuộc; riêng `#20` bắt đầu sau `#16` và `#18`, `#21` sau `#18` và `#19`, `#22` sau `#21`, `#23` sau `#22`.

**Cơ sở lập lịch:** cửa sổ 8 tuần tính từ `21/12/2026` đến `14/02/2027`; effort lấy từ E trong PERT, người phụ trách và quan hệ phụ thuộc lấy theo PERT/GitHub. Effort gói có nhiều người phụ trách chia đều giữa các assignee như quy ước ở trên. `26 giờ` đào tạo/Pair Work (Đạt 6h, Sơn 6h, Minh 3h, Hùng 11h) được tính vào giới hạn tuần và đặt trước phần việc. Với Issue đã đóng, GitHub không có Start Date thực tế; cột Start Date ghi ngày tạo Issue để làm mốc hồ sơ, không khẳng định ngày bắt đầu làm. Target Date là ngày đóng thực tế. Với Issue đang mở, cả hai ngày là lịch **đề xuất**, chưa phải trường ngày đã cập nhật trên GitHub Project.

> **Sai khác cần PM rà soát:** GitHub ghi `#9` đã đóng ngày `14/12/2026` dù khai báo phụ thuộc `#8` (hiện vẫn đang mở); tương tự, `#19` đã đóng ngày `18/12/2026` nhưng khai báo phụ thuộc `#18` (đang mở). Bảng giữ nguyên ngày đóng thực tế của hai Issue, không diễn giải việc đóng là bằng chứng các phụ thuộc đã hoàn tất.

| WBS | Issue | Người phụ trách theo PERT | Start Date | Target Date | Trạng thái / căn cứ |
| --- | ---: | --- | --- | --- | --- |
| 1.1.1 | [#1](https://github.com/DinhDat06/project-qldacnttt/issues/1) | `SonKhuat080706` | 12/12/2026 | 12/12/2026 | Đã đóng; ngày tạo / ngày đóng GitHub |
| 1.1.2 | [#3](https://github.com/DinhDat06/project-qldacnttt/issues/3) | `DinhDat06` | 12/12/2026 | 14/12/2026 | Đã đóng; ngày tạo / ngày đóng GitHub |
| 1.1.3 | [#5](https://github.com/DinhDat06/project-qldacnttt/issues/5) | `DinhDat06` | 12/12/2026 | 14/12/2026 | Đã đóng; ngày tạo / ngày đóng GitHub |
| 1.2.1 | [#2](https://github.com/DinhDat06/project-qldacnttt/issues/2) | `SonKhuat080706` | 12/12/2026 | 12/12/2026 | Đã đóng; ngày tạo / ngày đóng GitHub |
| 1.2.2 | [#6](https://github.com/DinhDat06/project-qldacnttt/issues/6) | `minhhihi01` | 12/12/2026 | 14/12/2026 | Đã đóng; ngày tạo / ngày đóng GitHub |
| 1.2.3 | [#7](https://github.com/DinhDat06/project-qldacnttt/issues/7) | `glitchez1761` | 12/12/2026 | 14/12/2026 | Đã đóng; ngày tạo / ngày đóng GitHub |
| 1.3.1 | [#8](https://github.com/DinhDat06/project-qldacnttt/issues/8) | `DinhDat06` | 24/12/2026 | 29/12/2026 | Đề xuất |
| 1.3.2 | [#9](https://github.com/DinhDat06/project-qldacnttt/issues/9) | `glitchez1761` | 12/12/2026 | 14/12/2026 | Đã đóng; ngày tạo / ngày đóng GitHub |
| 1.3.3 | [#10](https://github.com/DinhDat06/project-qldacnttt/issues/10) | `DinhDat06` | 08/01/2027 | 16/01/2027 | Đề xuất |
| 2.1.1 | [#11](https://github.com/DinhDat06/project-qldacnttt/issues/11) | `SonKhuat080706` | 24/12/2026 | 31/12/2026 | Đề xuất |
| 2.1.2 | [#12](https://github.com/DinhDat06/project-qldacnttt/issues/12) | `DinhDat06` | 16/01/2027 | 21/01/2027 | Đề xuất |
| 2.2.1 | [#13](https://github.com/DinhDat06/project-qldacnttt/issues/13) | `SonKhuat080706` | 31/12/2026 | 05/01/2027 | Đề xuất |
| 2.2.2 | [#14](https://github.com/DinhDat06/project-qldacnttt/issues/14) | `SonKhuat080706` | 10/01/2027 | 15/01/2027 | Đề xuất |
| 2.3.1 | [#15](https://github.com/DinhDat06/project-qldacnttt/issues/15) | `SonKhuat080706` | 23/01/2027 | 28/01/2027 | Đề xuất |
| 2.3.2 | [#16](https://github.com/DinhDat06/project-qldacnttt/issues/16) | `glitchez1761` | 31/01/2027 | 04/02/2027 | Đề xuất |
| 3.1.1 | [#17](https://github.com/DinhDat06/project-qldacnttt/issues/17) | `SonKhuat080706` | 05/01/2027 | 10/01/2027 | Đề xuất |
| 3.1.2 | [#18](https://github.com/DinhDat06/project-qldacnttt/issues/18) | `glitchez1761` | 10/01/2027 | 15/01/2027 | Đề xuất |
| 3.2.1 | [#19](https://github.com/DinhDat06/project-qldacnttt/issues/19) | `minhhihi01` | 12/12/2026 | 18/12/2026 | Đã đóng; ngày tạo / ngày đóng GitHub |
| 3.2.2 | [#20](https://github.com/DinhDat06/project-qldacnttt/issues/20) | `minhhihi01` | 08/02/2027 | 16/02/2027 | Đề xuất; dời sau #16, #18 |
| 3.3.1 | [#21](https://github.com/DinhDat06/project-qldacnttt/issues/21) | `minhhihi01` | 16/01/2027 | 23/01/2027 | Đề xuất; dời sau #18, #19 |
| 3.3.2 | [#22](https://github.com/DinhDat06/project-qldacnttt/issues/22) | `minhhihi01` | 23/01/2027 | 31/01/2027 | Đề xuất; dời sau #21 |
| 3.3.3 | [#23](https://github.com/DinhDat06/project-qldacnttt/issues/23) | `glitchez1761` | 13/02/2027 | 18/02/2027 | Đề xuất; dời sau #22 |
| 4.1.1 | [#24](https://github.com/DinhDat06/project-qldacnttt/issues/24) | `glitchez1761` | 27/12/2026 | 31/12/2026 | Đề xuất |
| 4.1.2 | [#25](https://github.com/DinhDat06/project-qldacnttt/issues/25) | `glitchez1761` | 31/12/2026 | 02/01/2027 | Đề xuất; sau #24 |
| 4.2.1 | [#26](https://github.com/DinhDat06/project-qldacnttt/issues/26) | `DinhDat06` | 02/01/2027 | 08/01/2027 | Đề xuất; sau #25 |
| 4.2.2 | [#27](https://github.com/DinhDat06/project-qldacnttt/issues/27) | `minhhihi01` | 08/01/2027 | 16/01/2027 | Đề xuất; sau #26 |
| 4.3.1 | [#28](https://github.com/DinhDat06/project-qldacnttt/issues/28) | `SonKhuat080706` | 16/01/2027 | 23/01/2027 | Đề xuất; sau #27 |
| 4.3.2 | [#29](https://github.com/DinhDat06/project-qldacnttt/issues/29) | `glitchez1761` | 16/01/2027 | 21/01/2027 | Đề xuất; sau #27 |
| 5.1.1 | [#30](https://github.com/DinhDat06/project-qldacnttt/issues/30) | `DinhDat06` | 21/01/2027 | 26/01/2027 | Đề xuất; sau #29 |
| 5.1.2 | [#31](https://github.com/DinhDat06/project-qldacnttt/issues/31) | `SonKhuat080706`, `glitchez1761` | 28/01/2027 | 31/01/2027 | Đề xuất; sau #30 |
| 5.2.1 | [#32](https://github.com/DinhDat06/project-qldacnttt/issues/32) | `DinhDat06`, `SonKhuat080706` | 31/01/2027 | 03/02/2027 | Đề xuất; sau #31 |
| 5.2.2 | [#33](https://github.com/DinhDat06/project-qldacnttt/issues/33) | `DinhDat06` | 03/02/2027 | 08/02/2027 | Đề xuất; sau #29 |
| 5.3.1 | [#34](https://github.com/DinhDat06/project-qldacnttt/issues/34) | `glitchez1761`, `minhhihi01` | 04/02/2027 | 08/02/2027 | Đề xuất; sau #32 |
| 5.3.2 | [#35](https://github.com/DinhDat06/project-qldacnttt/issues/35) | `glitchez1761` | 08/02/2027 | 13/02/2027 | Đề xuất; sau #34 |
| 6.1.1 | [#39](https://github.com/DinhDat06/project-qldacnttt/issues/39) | `DinhDat06` | 13/02/2027 | 17/02/2027 | Đề xuất; sau #35; tên Issue cần đối chiếu WBS |
| 6.1.2 | [#36](https://github.com/DinhDat06/project-qldacnttt/issues/36) | `SonKhuat080706`, `minhhihi01` | 16/02/2027 | 18/02/2027 | Đề xuất; sau #35 |
| 6.2.1 | [#37](https://github.com/DinhDat06/project-qldacnttt/issues/37) | `SonKhuat080706`, `minhhihi01` | 18/02/2027 | 21/02/2027 | Đề xuất; sau #36 |
| 6.2.2 | [#38](https://github.com/DinhDat06/project-qldacnttt/issues/38) | `DinhDat06`, `glitchez1761` | 21/02/2027 | 23/02/2027 | Đề xuất; sau #37 |

Đối soát tải theo lịch đề xuất (đã gồm đào tạo/Pair Work; các số là giờ kế hoạch trong tuần, không phải timesheet):

| Tuần | Khoảng ngày | Đạt | Sơn | Minh | Hùng | Kiểm tra |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | 21–27/12/2026 | 12.00 | 12.00 | 3.00 | 12.00 | Đạt |
| 2 | 28/12/2026–03/01/2027 | 4.50 | 12.00 | 0.00 | 9.83 | Đạt |
| 3 | 04–10/01/2027 | 12.00 | 12.00 | 3.84 | 0.67 | Đạt |
| 4 | 11–17/01/2027 | 12.00 | 10.83 | 12.00 | 11.50 | Đạt |
| 5 | 18–24/01/2027 | 11.67 | 12.00 | 12.00 | 5.83 | Đạt |
| 6 | 25–31/01/2027 | 3.82 | 12.00 | 10.83 | 5.83 | Đạt |
| 7 | 01–07/02/2027 | 12.00 | 4.50 | 5.33 | 12.00 | Đạt |
| 8 | 08–14/02/2027 | 3.83 | 0.00 | 12.00 | 12.00 | Đạt |
| 9 | 15–21/02/2027 | 5.00 | 8.67 | 11.00 | 7.67 | Đạt; ngoài cửa sổ 8 tuần |
| 10 | 22–28/02/2027 | 3.16 | 0.00 | 0.00 | 3.16 | Đạt; ngoài cửa sổ 8 tuần |

**Kết quả Resource Leveling:** không thể hoàn tất cả 30 Issue đang mở trong cửa sổ 8 tuần `21/12/2026–14/02/2027` nếu giữ effort PERT, phụ thuộc GitHub, 26 giờ đào tạo/Pair Work và trần `12 giờ/người/tuần`. Lịch khả thi theo các giả định trên kết thúc `23/02/2027`; `#20`, `#23`, `#36`–`#39` vượt mốc 8 tuần. Đây là lịch đề xuất để nhóm/PM xem xét, không phải ngày đã được áp dụng trên Project. Muốn giữ mốc 8 tuần cần PM/nhóm phê duyệt thay đổi effort, phạm vi, capacity hoặc cách chia việc; không tự ép ngày hay ghi là đã đạt.

## 4. Skill Gap, SPOF và phương án dự phòng

| WBS / năng lực trọng yếu | Bằng chứng kỹ năng hiện có | Skill Gap / SPOF cần quản lý | Phương án dự phòng |
| --- | --- | --- | --- |
| 2.1.2, 4.2.1: lựa chọn thuật toán và xử lý URL | Đạt được chấm 2 ở Python/ML và hệ thống; Minh được chấm 4 ở các lĩnh vực này. | Skill gap nếu Đạt thực hiện độc lập phần kỹ thuật. | Pair Work Đạt–Minh; rà soát cách chạy và tiêu chí kỹ thuật trước khi nhận hoàn toàn. |
| 2.3.1, 3.1.1: kiến trúc và thu thập dữ liệu | Sơn được chấm 2 về hệ thống, 3 về dữ liệu; Minh được chấm 4 ở hệ thống/dữ liệu. | Cần hỗ trợ ở thiết kế kiến trúc; dữ liệu vẫn phụ thuộc license/nguồn hợp pháp. | Pair review Sơn–Minh cho kiến trúc; Sơn xác minh nguồn/giấy phép cùng QA trước thu thập. |
| 2.3.2, 3.1.2, 3.3.3, 4.1.1, 4.3.2: thiết kế, dữ liệu, đánh giá ML, môi trường và tích hợp | Hùng được chấm 2 về hệ thống, dữ liệu và Python/ML; Minh được chấm 4 ở các kỹ năng kỹ thuật liên quan. | Phân công đề xuất hiện giao các gói kỹ thuật cho thành viên có điểm sơ bộ thấp hơn yêu cầu; nếu không có Pair Work, đây là skill gap. Minh vẫn là SPOF cho huấn luyện/so sánh mô hình `3.3.1–3.3.2` và API `4.2.2`. | Pair Work Hùng–Minh theo từng WBS; hướng dẫn chạy, review chéo, backup thực hiện lại pipeline/API trước nghiệm thu. |
| 4.3.1: Web UI | Sơn được chấm 3 về Frontend/Web UI; Minh mức 2. | Cần review ở điểm kết nối UI/API. | Sơn triển khai UI; ghép cặp với người phụ trách API để kiểm tra hợp đồng và demo. |
| 5.1–5.3: QA, kiểm thử và báo cáo | Hùng mức 4 ở kiểm thử/QA; thành viên khác mức 2–3. | QA/PMO tập trung ở Hùng; cần duy trì backup khi phát sinh bug. | Pair Work Hùng–Sơn cho kịch bản; Hùng–Minh cho lỗi kỹ thuật/hồi quy; phân công R phải theo RACI được duyệt. |
| Đào tạo / Pair Work | Skill Matrix là đánh giá sơ bộ, chưa có minh chứng tự chấm. | Giờ đào tạo của người học và giờ hỗ trợ của mentor chưa được lượng hóa; PERT hiện chưa tách rõ phần effort này. | Trước khi khóa baseline, ước lượng giờ theo từng gap, ghi vào BoE của WBS tương ứng và tính lại utilization. |

---

## 5. Đánh giá tính khả thi

| Câu hỏi | Kết luận hiện tại | Căn cứ / điều kiện |
| --- | --- | --- |
| Dataset có giấy phép gì? | **Có thể dùng có điều kiện ghi công.** | Trang chính thức UCI ghi PhiUSIIL Phishing URL Dataset theo giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); phải ghi công tác giả và dẫn nguồn dataset/DOI ([UCI](https://archive.ics.uci.edu/dataset/967/phiusiil-phishing-url-dataset), [DOI](https://doi.org/10.1016/j.cose.2023.103545)). Chưa có bằng chứng nhóm đã tải hoặc lưu trữ dữ liệu. |
| Dataset có bao nhiêu mẫu có nhãn? | **Trang UCI công bố 235.795 mẫu:** 134.850 Legitimate và 100.945 Phishing; nhãn `1` là Legitimate, `0` là Phishing. | Đây là số liệu mô tả của dataset trên UCI, không phải số mẫu nhóm đã tải/kiểm tra. Chỉ ghi số mẫu thực dùng sau khi hoàn tất Issue #17–#18 và lưu kết quả kiểm tra. |
| Cấu hình GPU/RAM ra sao? | **Dự kiến chạy được mô hình nhẹ trên CPU (chưa chạy thử); đã xác minh cấu hình 4/4 máy.** | Theo [file 01, mục 5.1](./01_co_cau_va_nang_luc_nguon_luc.md): Đạt 16 GB RAM chuẩn hóa/24 GB thực tế (Intel UHD tích hợp), Minh 16 GB RAM (Ryzen 5 7535HS, GPU rời AMD RX 6550M 4 GB), Hùng 16 GB RAM (i5-12450H, GPU rời NVIDIA RTX 3050 ~4 GB), Sơn 16 GB RAM (i5-12450HX, GPU rời NVIDIA RTX 3050 6 GB) — hai máy có CUDA. Ưu tiên Scikit-learn/CPU và xử lý theo batch; Google Colab miễn phí không đảm bảo GPU hay quota ([FAQ chính thức](https://research.google.com/colaboratory/faq.html)). |
| Ngân sách API/hosting là bao nhiêu? | **0 VNĐ theo baseline.** | Không dùng API trả phí, VPS hoặc hosting/database trả phí; demo FastAPI cục bộ. Chỉ cân nhắc dịch vụ miễn phí nếu điều khoản phù hợp và PM duyệt, không ghi nhận là tài nguyên đã sẵn có. |
| Hết hạn mức miễn phí thì làm gì? | **Fallback cục bộ, không mua thêm hoặc tìm cách vượt giới hạn.** | Chuyển sang mô hình Scikit-learn nhẹ trên CPU, giảm batch/kích thước thử nghiệm, chạy FastAPI localhost hoặc demo API/CLI. Nếu vẫn không đáp ứng tiêu chí, báo PM để điều chỉnh phạm vi/lịch bằng Change Request; không phụ thuộc GPU/API trả phí. |

**Điều kiện khả thi về tiến độ:** E cơ sở `346.00 giờ` cộng `26 giờ` đào tạo/Pair Work là `371.99 giờ`, dưới capacity nhóm `384 giờ` về tổng lượng. Tuy nhiên, lịch phụ thuộc với giới hạn `12 giờ/người/tuần` kết thúc `23/02/2027`, vượt cửa sổ 8 tuần đến `14/02/2027`; đây là xung đột tiến độ, không được kết luận là lịch 8 tuần đã khả thi. Nếu dùng hết reserve, tổng `397.90 giờ` còn vượt capacity `13.90 giờ`.

---

## 6. Kết luận

1. Phân bổ sau Resource Smoothing có utilization `85.76%–95.83%`; khi cộng `26 giờ` đào tạo/Pair Work, tải dự kiến lần lượt là Đạt `92.01%`, Sơn `97.40%`, Minh `98.96%`, Hùng `99.13%`.
2. Kế hoạch 38 Issue giữ trần `12 giờ/người/tuần` theo mô hình ước lượng, nhưng không vừa trong 8 tuần: lịch đề xuất kết thúc `23/02/2027`. Các ngày mở Issue là đề xuất, chưa được áp dụng trên GitHub; 16 thay đổi RACI chờ PM duyệt.
3. Nếu dùng hết contingency reserve `51.90 giờ`, tổng effort `397.90 giờ` vượt capacity `13.90 giờ`. Khả thi về dữ liệu/phần cứng có điều kiện: UCI công bố PhiUSIIL CC BY 4.0 với 235.795 mẫu, nhưng nhóm chưa có bằng chứng đã tải/kiểm tra dataset hoặc xác minh cấu hình máy thật.
