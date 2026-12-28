# 03. Đánh Giá Và Cân Bằng Nguồn Lực

## 1. Cơ sở đánh giá

- **Dự án:** Ứng dụng AI phát hiện URL và website lừa đảo (Phishing), nhóm `nhom6-66httt2`.
> (đã cập nhật theo CR-02: ngày 0 là 01/12/2026, khung 156 ngày, hạn 05/05/2027)
- **Thời lượng baseline:** 156 ngày (22,29 tuần), từ `01/12/2026` đến hạn chót `05/05/2027`; phạm vi theo lịch TH4 kết thúc dự kiến `10/03/2027`. Hạn gốc của học phần `14/02/2027` cách ngày 0 `76 ngày`; khung 8 tuần (`56 ngày`) chỉ là cửa sổ lập kế hoạch ban đầu, không phải khoảng cách tới hạn gốc. CR-02 đề xuất gia hạn và đang chờ duyệt.
- **Capacity mỗi người:** `156/7 × 16 × 0.75 = 267.43 giờ` (12 giờ hữu dụng/người/tuần); tổng capacity nhóm là `1.069.71 giờ`.
- **Demand:** tổng E Bottom-Up của 38 gói WBS cấp 3 là `346.00 giờ`, chưa gồm Contingency Reserve 15% (`51.90 giờ`). Demand kế hoạch gồm dự phòng là `397.90 giờ`.
- **Nguồn đối chiếu:** [Bảng PERT WBS](./02_bang_uoc_luong_pert_wbs.md), [Cơ cấu và năng lực nguồn lực](./01_co_cau_va_nang_luc_nguon_luc.md), [Tuyên bố phạm vi](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [Bảng ánh xạ WBS-Issues](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

---

## 2. Capacity và Demand trước cân bằng

Demand dưới đây phân bổ E theo phân công trước Resource Smoothing. Với gói có nhiều người phụ trách, E của gói được chia đều giữa các tên để không đếm trùng tổng effort. Đây là cách phân bổ phân tích; E là effort toàn gói, không phải estimate đã nhập trên Project.

| Thành viên | Vai trò | Available Hours | E được giao trước cân bằng | Utilization | Trạng thái |
| --- | --- | ---: | ---: | ---: | --- |
| Nguyễn Đình Đạt (`DinhDat06`) | PM | 267.43 | 63.33 | 23.68% | Dư tải |
| Khuất Duy Sơn (`SonKhuat080706`) | BA | 267.43 | 70.16 | 26.24% | Dư tải |
| Chu Văn Minh (`minhhihi01`) | Dev/AI | 267.43 | 178.67 | 66.81% | Tối ưu |
| Đỗ Mạnh Hùng (`glitchez1761`) | QA/PMO | 267.43 | 33.83 | 12.65% | Dư tải |
| **Tổng nhóm** | | **1.069.71** | **345.99\*** | **32.34%\*** | **Tối ưu hóa chênh lệch tải** |

`Utilization = E được giao / Available Hours × 100%`. Đạt `23.68%`, Sơn `26.24%`, Hùng `12.65%` thuộc Dư tải (`< 60%`); Minh `66.81%` thuộc Tối ưu (`60%–85%`). Tổng từng người có thể lệch `0.01 giờ` so với `346.00` do cộng các E đã làm tròn hai chữ số trong bảng PERT.

| Kiểm tra giới hạn | Kết quả |
| --- | ---: |
| Capacity nhóm trong 156 ngày (`12 giờ hữu dụng/tuần/người`, sau Focus Factor) | 1.069.71 giờ |
| Demand E trước dự phòng | 346.00 giờ |
| Chênh lệch capacity trước dự phòng | **+723.71 giờ (Đủ tải)** |
| Demand gồm dự phòng 15% | 397.90 giờ |
| Capacity còn lại sau E baseline | 723.71 giờ |
| Capacity còn lại sau cả dự phòng 15% | **671.81 giờ** |
| Dự phòng 51.90 giờ có capacity bao phủ | Có |

---

## 3. Phương án cân bằng tải (Resource Smoothing) và bảng Sau cân bằng

Để giảm chênh lệch tải và SPOF, tài liệu ghi nhận phương án **Resource Smoothing đề xuất** — điều chuyển một số gói WBS từ `minhhihi01` sang `glitchez1761`, `DinhDat06` và `SonKhuat080706`, giữ nguyên Acceptance Criteria và Out-of-Scope. Chênh lệch trước cân bằng là `66.81% − 12.65% = 54.16 điểm phần trăm`, chủ yếu do Minh nhận phần lớn gói kỹ thuật AI/dữ liệu/API trong khi Hùng còn dư tải; sau cân bằng, chênh lệch giảm còn `34.40% − 30.79% = 3.61 điểm phần trăm`. Minh không còn ở trạng thái quá tải theo khung 156 ngày, nhưng việc phân tán trách nhiệm vẫn giảm SPOF và tận dụng kỹ năng. Phương án mới đã được phản ánh trong cột người phụ trách của PERT, Assignee của 38/38 Issue trên GitHub (kiểm tra ngày 28/12/2026) và ma trận RACI; phiếu thay đổi phân công `CR-03` đã được cả nhóm xác nhận ngày 28/12/2026.

- **Chuyển sang Đỗ Mạnh Hùng (`glitchez1761`) (`+50.33 giờ`):** `#24` (`4.1.1`: `6.33h`), `#25` (`4.1.2`: `4.50h`), `#18` (`3.1.2`: `9.00h`), `#23` (`3.3.3`: `9.00h`), `#16` (`2.3.2`: `8.33h`), `#29` (`4.3.2`: `9.00h`), `#31` (`5.1.2`: `+4.17h`).
- **Chuyển sang Nguyễn Đình Đạt (`DinhDat06`) (`+19.00 giờ`):** `#12` (`2.1.2`: `8.67h`), `#26` (`4.2.1`: `10.33h`).
- **Chuyển sang Khuất Duy Sơn (`SonKhuat080706`) (`+17.34 giờ`):** `#15` (`2.3.1`: `8.67h`), `#17` (`3.1.1`: `8.67h`).
- **Chu Văn Minh (`minhhihi01`) giữ lại phần lõi AI & API (`92.00 giờ`):** `#6` (`1.2.2`), `#19` (`3.2.1`), `#20` (`3.2.2`), `#21` (`3.3.1`), `#22` (`3.3.2`), `#27` (`4.2.2`).

### Bảng so sánh Trước – Sau cân bằng

Phân công trước đây khớp với PERT trước khi thay đổi; phân công “sau” là kế hoạch tính toán. E của các gói có nhiều người phụ trách được chia đều giữa assignees để tổng E không bị đếm trùng. Đây là giả định phân bổ cần nhóm duyệt.

| Thành viên | Vai trò | Available Hours | E trước (giờ) | Utilization trước | **E sau cân bằng (giờ)** | **Utilization sau** | **Giờ điều chuyển (giờ)** | **Cách xử lý** | **Ngày thay đổi** | Trạng thái sau |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| Nguyễn Đình Đạt (`DinhDat06`) | PM | 267.43 | 63.33 | 23.68% | **82.33** | **30.79%** | **+19.00** | Resource Smoothing | 14/12/2026 | Dư tải |
| Khuất Duy Sơn (`SonKhuat080706`) | BA | 267.43 | 70.16 | 26.24% | **87.50** | **32.72%** | **+17.34** | Resource Smoothing | 14/12/2026 | Dư tải |
| Chu Văn Minh (`minhhihi01`) | Dev/AI | 267.43 | 178.67 | 66.81% | **92.00** | **34.40%** | **-86.67** | Resource Smoothing | 14/12/2026 | Dư tải |
| Đỗ Mạnh Hùng (`glitchez1761`) | QA/PMO | 267.43 | 33.83 | 12.65% | **84.16** | **31.47%** | **+50.33** | Resource Smoothing | 14/12/2026 | Dư tải |
| **Tổng nhóm** | | **1.069.71** | **345.99\*** | **32.34%\*** | **345.99\*** | **32.34%\*** | **0.00** | **Resource Smoothing** | **14/12/2026** | **Đã áp dụng trên GitHub; nhóm đã xác nhận CR-03** |

> **Kết quả tính toán:** Với E baseline chưa gồm dự phòng, các utilization sau cân bằng đều Dư tải: cao nhất `34.40%`, thấp nhất `30.79%`, chênh lệch **3.61 điểm phần trăm** (đạt khuyến nghị `≤ 20` điểm). Utilization thấp là do capacity cả nhóm tăng theo khung 156 ngày trong khi tổng E giữ nguyên. Phân công này đã khớp RACI và Assignee trên GitHub.

### Mức tải khi cộng 26 giờ đào tạo/Pair Work

Giờ đào tạo và mentor lấy theo kế hoạch tại Mục 3.2 của [file 01](./01_co_cau_va_nang_luc_nguon_luc.md); đây là effort dự kiến, chưa phải timesheet.

| Thành viên | E sau cân bằng (giờ) | Giờ đào tạo/Pair Work | Tổng effort (giờ) | Available Hours | Utilization sau đào tạo |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nguyễn Đình Đạt (`DinhDat06`) | 82.33 | 6 | 88.33 | 267.43 | **33.03%** |
| Khuất Duy Sơn (`SonKhuat080706`) | 87.50 | 6 | 93.50 | 267.43 | **34.96%** |
| Chu Văn Minh (`minhhihi01`) | 92.00 | 3 | 95.00 | 267.43 | **35.52%** |
| Đỗ Mạnh Hùng (`glitchez1761`) | 84.16 | 11 | 95.16 | 267.43 | **35.58%** |
| **Tổng nhóm** | **345.99** | **26** | **371.99** | **1.069.71** | **34.77%** |

**Tình trạng áp dụng:** **16 mã WBS** đã được đồng bộ người `R` giữa RACI, [bảng PERT](./02_bang_uoc_luong_pert_wbs.md) và Assignee trên GitHub; thay đổi được ghi ở `CR-03` trong Change Log của RACI và đã được cả nhóm xác nhận. Dự phòng `51.90 giờ` là buffer riêng; tổng effort có dự phòng là `397.90 giờ`, vẫn còn `671.81 giờ` capacity sau dự phòng, không tồn tại tình trạng vượt capacity.

### 3.1. Resource Leveling — đối soát phân bổ giờ tuần

Theo GitHub, các Issue WBS là `#1–#3` và `#5–#39` (38 Issue); `#4` là CR-01, không thuộc WBS. Issue `#19` đã đóng ngày `18/12/2026`. PERT E của `#19–#22` là `12.67 + 13.33 + 12.67 + 13.33 = 52.00 giờ`; đây là effort ước lượng, không phải giờ đã ghi nhận.

**Phạm vi và cách dùng các bảng:** Bảng Issue bên dưới dùng đúng Schedule Baseline của TH4 ([Gantt](../04-lich-bieu-va-duong-gang/03_bieu_do_gantt_va_toi_uu_tien_do.md)): `100 ngày`, kết thúc `10/03/2027`; các ngày này đã khớp `Start date`/`Target date` trên Project #3. Cột cuối ghi trạng thái thật trên GitHub ngày 28/12/2026. Bảng giờ theo tuần phía sau là **bản phân bổ lập trước khi chốt baseline TH4**, gồm 10 kỳ tuần từ `01/12/2026`; số giờ là ước tính, không phải timesheet, không bao phủ toàn bộ effort 38 Issue và không dùng để suy ra ngày kết thúc. CR-02 đề xuất hạn `05/05/2027` và vẫn chờ duyệt. Effort gói có nhiều người phụ trách được chia đều; `26 giờ` đào tạo/Pair Work (Đạt 6h, Sơn 6h, Minh 3h, Hùng 11h) được tính trong phân bổ.

> **Sai khác cần PM rà soát:** `#9` đã đóng ngày `14/12/2026` dù phụ thuộc `#8` (còn mở); `#19` đã đóng ngày `18/12/2026` dù phụ thuộc `#18` (còn mở). Bảng giữ nguyên ngày đóng thực tế, không diễn giải việc đóng là bằng chứng các phụ thuộc đã hoàn tất.

| WBS | Issue | Người phụ trách theo PERT | Start Date | Target Date | Trạng thái GitHub (28/12/2026) |
| --- | ---: | --- | --- | --- | --- |
| 1.1.1 | [#1](https://github.com/DinhDat06/project-qldacnttt/issues/1) | `SonKhuat080706` | 01/12/2026 | 02/12/2026 | Đã đóng 12/12/2026 |
| 1.1.2 | [#3](https://github.com/DinhDat06/project-qldacnttt/issues/3) | `DinhDat06` | 03/12/2026 | 06/12/2026 | Đã đóng 14/12/2026 |
| 1.1.3 | [#5](https://github.com/DinhDat06/project-qldacnttt/issues/5) | `DinhDat06` | 03/12/2026 | 04/12/2026 | Đã đóng 14/12/2026 |
| 1.2.1 | [#2](https://github.com/DinhDat06/project-qldacnttt/issues/2) | `SonKhuat080706` | 07/12/2026 | 10/12/2026 | Đã đóng 12/12/2026 |
| 1.2.2 | [#6](https://github.com/DinhDat06/project-qldacnttt/issues/6) | `minhhihi01` | 11/12/2026 | 18/12/2026 | Đã đóng 14/12/2026 |
| 1.2.3 | [#7](https://github.com/DinhDat06/project-qldacnttt/issues/7) | `glitchez1761` | 19/12/2026 | 23/12/2026 | Đã đóng 14/12/2026 |
| 1.3.1 | [#8](https://github.com/DinhDat06/project-qldacnttt/issues/8) | `DinhDat06` | 19/12/2026 | 23/12/2026 | Đang mở; đã quá Target Date |
| 1.3.2 | [#9](https://github.com/DinhDat06/project-qldacnttt/issues/9) | `glitchez1761` | 24/12/2026 | 27/12/2026 | Đã đóng 14/12/2026 |
| 1.3.3 | [#10](https://github.com/DinhDat06/project-qldacnttt/issues/10) | `DinhDat06` | 26/12/2026 | 02/01/2027 | Đang mở |
| 2.1.1 | [#11](https://github.com/DinhDat06/project-qldacnttt/issues/11) | `SonKhuat080706` | 03/12/2026 | 10/12/2026 | Đang mở; đã quá Target Date |
| 2.1.2 | [#12](https://github.com/DinhDat06/project-qldacnttt/issues/12) | `DinhDat06` | 11/12/2026 | 16/12/2026 | Đang mở; đã quá Target Date |
| 2.2.1 | [#13](https://github.com/DinhDat06/project-qldacnttt/issues/13) | `SonKhuat080706` | 11/12/2026 | 15/12/2026 | Đang mở; đã quá Target Date |
| 2.2.2 | [#14](https://github.com/DinhDat06/project-qldacnttt/issues/14) | `SonKhuat080706` | 16/12/2026 | 20/12/2026 | Đang mở; đã quá Target Date |
| 2.3.1 | [#15](https://github.com/DinhDat06/project-qldacnttt/issues/15) | `SonKhuat080706` | 21/12/2026 | 26/12/2026 | Đang mở; đã quá Target Date |
| 2.3.2 | [#16](https://github.com/DinhDat06/project-qldacnttt/issues/16) | `glitchez1761` | 27/12/2026 | 31/12/2026 | Đang mở |
| 3.1.1 | [#17](https://github.com/DinhDat06/project-qldacnttt/issues/17) | `SonKhuat080706` | 11/12/2026 | 16/12/2026 | Đã đóng 21/12/2026 |
| 3.1.2 | [#18](https://github.com/DinhDat06/project-qldacnttt/issues/18) | `glitchez1761` | 17/12/2026 | 22/12/2026 | Đang mở; đã quá Target Date |
| 3.2.1 | [#19](https://github.com/DinhDat06/project-qldacnttt/issues/19) | `minhhihi01` | 23/12/2026 | 30/12/2026 | Đã đóng 18/12/2026 |
| 3.2.2 | [#20](https://github.com/DinhDat06/project-qldacnttt/issues/20) | `minhhihi01` | 01/01/2027 | 08/01/2027 | Đang mở |
| 3.3.1 | [#21](https://github.com/DinhDat06/project-qldacnttt/issues/21) | `minhhihi01` | 31/12/2026 | 07/01/2027 | Đang mở |
| 3.3.2 | [#22](https://github.com/DinhDat06/project-qldacnttt/issues/22) | `minhhihi01` | 08/01/2027 | 15/01/2027 | Đang mở |
| 3.3.3 | [#23](https://github.com/DinhDat06/project-qldacnttt/issues/23) | `glitchez1761` | 16/01/2027 | 21/01/2027 | Đang mở |
| 4.1.1 | [#24](https://github.com/DinhDat06/project-qldacnttt/issues/24) | `glitchez1761` | 03/12/2026 | 06/12/2026 | Đang mở; đã quá Target Date |
| 4.1.2 | [#25](https://github.com/DinhDat06/project-qldacnttt/issues/25) | `glitchez1761` | 07/12/2026 | 09/12/2026 | Đang mở; đã quá Target Date |
| 4.2.1 | [#26](https://github.com/DinhDat06/project-qldacnttt/issues/26) | `DinhDat06` | 31/12/2026 | 06/01/2027 | Đang mở |
| 4.2.2 | [#27](https://github.com/DinhDat06/project-qldacnttt/issues/27) | `minhhihi01` | 22/01/2027 | 29/01/2027 | Đang mở |
| 4.3.1 | [#28](https://github.com/DinhDat06/project-qldacnttt/issues/28) | `SonKhuat080706` | 30/01/2027 | 09/02/2027 | Đang mở |
| 4.3.2 | [#29](https://github.com/DinhDat06/project-qldacnttt/issues/29) | `glitchez1761` | 10/02/2027 | 15/02/2027 | Đang mở |
| 5.1.1 | [#30](https://github.com/DinhDat06/project-qldacnttt/issues/30) | `DinhDat06` | 21/12/2026 | 25/12/2026 | Đang mở; đã quá Target Date |
| 5.1.2 | [#31](https://github.com/DinhDat06/project-qldacnttt/issues/31) | `SonKhuat080706`, `glitchez1761` | 26/12/2026 | 28/12/2026 | Đang mở |
| 5.2.1 | [#32](https://github.com/DinhDat06/project-qldacnttt/issues/32) | `DinhDat06`, `SonKhuat080706` | 16/02/2027 | 19/02/2027 | Đang mở |
| 5.2.2 | [#33](https://github.com/DinhDat06/project-qldacnttt/issues/33) | `DinhDat06` | 16/02/2027 | 21/02/2027 | Đang mở |
| 5.3.1 | [#34](https://github.com/DinhDat06/project-qldacnttt/issues/34) | `glitchez1761`, `minhhihi01` | 22/02/2027 | 25/02/2027 | Đang mở |
| 5.3.2 | [#35](https://github.com/DinhDat06/project-qldacnttt/issues/35) | `glitchez1761` | 26/02/2027 | 03/03/2027 | Đang mở |
| 6.1.1 | [#39](https://github.com/DinhDat06/project-qldacnttt/issues/39) | `DinhDat06` | 04/03/2027 | 07/03/2027 | Đang mở |
| 6.1.2 | [#36](https://github.com/DinhDat06/project-qldacnttt/issues/36) | `SonKhuat080706`, `minhhihi01` | 13/02/2027 | 15/02/2027 | Đang mở |
| 6.2.1 | [#37](https://github.com/DinhDat06/project-qldacnttt/issues/37) | `SonKhuat080706`, `minhhihi01` | 22/02/2027 | 24/02/2027 | Đang mở |
| 6.2.2 | [#38](https://github.com/DinhDat06/project-qldacnttt/issues/38) | `DinhDat06`, `glitchez1761` | 08/03/2027 | 10/03/2027 | Đang mở |

Đối soát tải theo bản phân bổ trước baseline TH4 (đã gồm đào tạo/Pair Work; các số là giờ kế hoạch trong tuần, không phải timesheet):

| Tuần | Khoảng ngày | Đạt | Sơn | Minh | Hùng | Kiểm tra |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | 01–07/12/2026 | 12.00 | 12.00 | 3.00 | 12.00 | Đạt |
| 2 | 08–14/12/2026 | 4.50 | 12.00 | 0.00 | 9.83 | Đạt |
| 3 | 15–21/12/2026 | 12.00 | 12.00 | 3.84 | 0.67 | Đạt |
| 4 | 22–28/12/2026 | 12.00 | 10.83 | 12.00 | 11.50 | Đạt |
| 5 | 29/12/2026–04/01/2027 | 11.67 | 12.00 | 12.00 | 5.83 | Đạt |
| 6 | 05–11/01/2027 | 3.82 | 12.00 | 10.83 | 5.83 | Đạt |
| 7 | 12–18/01/2027 | 12.00 | 4.50 | 5.33 | 12.00 | Đạt |
| 8 | 19–25/01/2027 | 3.83 | 0.00 | 12.00 | 12.00 | Đạt |
| 9 | 26/01–01/02/2027 | 5.00 | 8.67 | 11.00 | 7.67 | Đạt; kỳ tuần 9 |
| 10 | 02–08/02/2027 | 3.16 | 0.00 | 0.00 | 3.16 | Đạt; kỳ tuần 10 |

**Kết quả đối soát tải tuần:** Các kỳ tuần 1–8 có capacity tối đa `12 giờ/người`. Tuần Tết `01–07/02/2027` cắt qua hai kỳ: tuần 9 có 1 ngày Tết nên capacity là `11.14 giờ/người`; tuần 10 có 6 ngày Tết nên capacity là `6.86 giờ/người`. Mức tải cao nhất trong hai kỳ lần lượt là `11.00` và `3.16 giờ/người`, đều trong giới hạn. Đây chỉ là kiểm tra capacity của bảng giờ tuần; do bảng không chứa toàn bộ effort và không tính lại ES/EF theo mạng phụ thuộc, không suy ra ngày hoàn thành Resource Leveling từ các dòng này. Muốn chốt ngày kết thúc sau cân bằng tải phải lập lại lịch 38 gói theo CPM và capacity, bảo đảm không sớm hơn baseline `10/03/2027`; đến khi có phép tính đó, không công bố ngày kết thúc Resource Leveling.

> **Lưu ý:** Bảng Issue (theo baseline TH4) và bảng tải theo tuần (phân bổ cũ) chưa tạo thành một lịch Resource Leveling thống nhất. CPM của TH4 chưa cân bằng tải giữa các gói chạy song song của cùng một người; mọi thay đổi ngày/assignee cần PM rà soát và phê duyệt.

## 4. Skill Gap, SPOF và phương án dự phòng

| WBS / năng lực trọng yếu | Bằng chứng kỹ năng hiện có | Skill Gap / SPOF cần quản lý | Phương án dự phòng |
| --- | --- | --- | --- |
| 2.1.2, 4.2.1: lựa chọn thuật toán và xử lý URL | Đạt được chấm 2 ở Python/ML và hệ thống; Minh được chấm 4 ở các lĩnh vực này. | Skill gap nếu Đạt thực hiện độc lập phần kỹ thuật. | Pair Work Đạt–Minh; rà soát cách chạy và tiêu chí kỹ thuật trước khi nhận hoàn toàn. |
| 2.3.1, 3.1.1: kiến trúc và thu thập dữ liệu | Sơn được chấm 2 về hệ thống, 3 về dữ liệu; Minh được chấm 4 ở hệ thống/dữ liệu. | Cần hỗ trợ ở thiết kế kiến trúc; dữ liệu vẫn phụ thuộc license/nguồn hợp pháp. | Pair review Sơn–Minh cho kiến trúc; Sơn xác minh nguồn/giấy phép cùng QA trước thu thập. |
| 2.3.2, 3.1.2, 3.3.3, 4.1.1, 4.3.2: thiết kế, dữ liệu, đánh giá ML, môi trường và tích hợp | Hùng được chấm 2 về hệ thống, dữ liệu và Python/ML; Minh được chấm 4 ở các kỹ năng kỹ thuật liên quan. | Phân công đề xuất hiện giao các gói kỹ thuật cho thành viên có điểm sơ bộ thấp hơn yêu cầu; nếu không có Pair Work, đây là skill gap. Minh vẫn là SPOF cho huấn luyện/so sánh mô hình `3.3.1–3.3.2` và API `4.2.2`. | Pair Work Hùng–Minh theo từng WBS; hướng dẫn chạy, review chéo, backup thực hiện lại pipeline/API trước nghiệm thu. |
| 4.3.1: Web UI | Sơn được chấm 3 về Frontend/Web UI; Minh mức 2. | Cần review ở điểm kết nối UI/API. | Sơn triển khai UI; ghép cặp với người phụ trách API để kiểm tra hợp đồng và demo. |
| 5.1–5.3: QA, kiểm thử và báo cáo | Hùng mức 4 ở kiểm thử/QA; thành viên khác mức 2–3. | QA/PMO tập trung ở Hùng; cần duy trì backup khi phát sinh bug. | Pair Work Hùng–Sơn cho kịch bản; Hùng–Minh cho lỗi kỹ thuật/hồi quy; phân công R phải theo RACI được duyệt. |
| Đào tạo / Pair Work | Skill Matrix là đánh giá sơ bộ, chưa có minh chứng tự chấm. | Đã lượng hóa `26 giờ` đào tạo/Pair Work theo từng gap (file 01, mục 3.2); phần này nằm ngoài E của PERT và lấy từ dự phòng. | Utilization sau khi cộng đào tạo đã tính ở Mục 3; từng thành viên tự chấm lại Skill Matrix kèm minh chứng. |

---

## 5. Đánh giá tính khả thi

| Câu hỏi | Kết luận hiện tại | Căn cứ / điều kiện |
| --- | --- | --- |
| Dataset có giấy phép gì? | **Có thể dùng có điều kiện ghi công.** | Trang chính thức UCI ghi PhiUSIIL Phishing URL Dataset theo giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); phải ghi công tác giả và dẫn nguồn dataset/DOI ([UCI](https://archive.ics.uci.edu/dataset/967/phiusiil-phishing-url-dataset), [DOI](https://doi.org/10.1016/j.cose.2023.103545)). Nhóm đã tải và kiểm tra tệp ngày 21/12/2026 (kích thước và SHA-256 ghi ở [file 01, mục 7](./01_co_cau_va_nang_luc_nguon_luc.md), Issue #17). |
| Dataset có bao nhiêu mẫu có nhãn? | **Trang UCI công bố 235.795 mẫu:** 134.850 Legitimate và 100.945 Phishing; nhãn `1` là Legitimate, `0` là Phishing. | Tệp nhóm tải ngày 21/12/2026 có đúng 235.795 dòng với tỷ lệ nhãn như UCI công bố, trong đó 425 URL trùng cần khử. Số mẫu thực dùng chốt sau khi làm sạch ở Issue #18. |
| Cấu hình GPU/RAM ra sao? | **Dự kiến chạy được mô hình nhẹ trên CPU (chưa chạy thử); đã xác minh cấu hình 4/4 máy.** | Theo [file 01, mục 5.1](./01_co_cau_va_nang_luc_nguon_luc.md): Đạt 16 GB RAM chuẩn hóa/24 GB thực tế (Intel UHD tích hợp), Minh 16 GB RAM (Ryzen 5 7535HS, GPU rời AMD RX 6550M 4 GB), Hùng 16 GB RAM (i5-12450H, GPU rời NVIDIA RTX 3050 ~4 GB), Sơn 16 GB RAM (i5-12450HX, GPU rời NVIDIA RTX 3050 6 GB) — hai máy có CUDA. Ưu tiên Scikit-learn/CPU và xử lý theo batch; Google Colab miễn phí không đảm bảo GPU hay quota ([FAQ chính thức](https://research.google.com/colaboratory/faq.html)). |
| Ngân sách API/hosting là bao nhiêu? | **0 VNĐ theo baseline.** | Không dùng API trả phí, VPS hoặc hosting/database trả phí; demo FastAPI cục bộ. Chỉ cân nhắc dịch vụ miễn phí nếu điều khoản phù hợp và PM duyệt, không ghi nhận là tài nguyên đã sẵn có. |
| Hết hạn mức miễn phí thì làm gì? | **Fallback cục bộ, không mua thêm hoặc tìm cách vượt giới hạn.** | Chuyển sang mô hình Scikit-learn nhẹ trên CPU, giảm batch/kích thước thử nghiệm, chạy FastAPI localhost hoặc demo API/CLI. Nếu vẫn không đáp ứng tiêu chí, báo PM để điều chỉnh phạm vi/lịch bằng Change Request; không phụ thuộc GPU/API trả phí. |

**Điều kiện khả thi về tiến độ:** E cơ sở `346.00 giờ` cộng `26 giờ` đào tạo/Pair Work là `371.99 giờ`, dưới capacity nhóm `1.069.71 giờ` theo khung 156 ngày. Bảng tải tuần ở Mục 3.1 là kiểm tra phân bổ từng kỳ, không xác định ngày kết thúc sau cân bằng tải. Baseline CPM chính thức kết thúc `10/03/2027`; hạn chót đề xuất `05/05/2027` còn dự trữ `56 ngày` theo CR-02 đang chờ duyệt. Capacity còn `671.81 giờ` sau dự phòng `51.90 giờ`.

---

## 6. Kết luận

1. Phân bổ sau Resource Smoothing có utilization `30.79%–34.40%`; khi cộng `26 giờ` đào tạo/Pair Work, tải dự kiến lần lượt là Đạt `33.03%`, Sơn `34.96%`, Minh `35.52%`, Hùng `35.58%`. Các mức đều Dư tải.
2. Xét tổng quỹ giờ, resource capacity không còn là nút thắt chính; chuỗi phụ thuộc tuần tự là nguồn quyết định baseline 100 ngày. Ngày và Assignee của 38/38 Issue trên GitHub đã khớp baseline TH4; 16 thay đổi RACI (`CR-03`) đã được cả nhóm xác nhận.
3. Tổng effort gồm dự phòng `397.90 giờ` vẫn nhỏ hơn capacity `1.069.71 giờ`; còn `671.81 giờ`, không có tình trạng vượt capacity. Dữ liệu và phần cứng khả thi: PhiUSIIL (CC BY 4.0, 235.795 mẫu) đã tải và kiểm tra, cấu hình 4/4 máy đã xác minh; thời gian huấn luyện thật còn phải đo ở WBS 3.3.1.
