# 03. Đánh Giá Và Cân Bằng Nguồn Lực

## 1. Cơ sở đánh giá

- **Dự án:** Ứng dụng AI phát hiện URL và website lừa đảo (Phishing), nhóm `nhom6-66httt2`.
- **Thời lượng baseline:** 8 tuần; thời gian rảnh thực tế thống nhất **16 giờ/người/tuần** (đã trừ lịch học/thi); Focus Factor `0.75`.
- **Capacity mỗi người:** `8 × 16 × 0.75 = 96 giờ`; tổng capacity nhóm là `384 giờ`.
- **Demand:** tổng E Bottom-Up của 38 gói WBS cấp 3 là `346.00 giờ`, chưa gồm Contingency Reserve 15% (`51.90 giờ`). Demand kế hoạch gồm dự phòng là `397.90 giờ`.
- **Nguồn đối chiếu:** [Bảng PERT WBS](./02_bang_uoc_luong_pert_wbs.md), [Cơ cấu và năng lực nguồn lực](./01_co_cau_va_nang_luc_nguon_luc.md), [Tuyên bố phạm vi](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [Bảng ánh xạ WBS-Issues](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

---

## 2. Capacity và Demand trước cân bằng

Demand dưới đây phân bổ E theo người phụ trách ghi trong bảng PERT ban đầu. Với gói có nhiều người phụ trách, E của gói được chia đều giữa các tên để không đếm trùng tổng effort.

| Thành viên | Vai trò | Available Hours | E được giao trước cân bằng | Utilization | Trạng thái |
|---|---|---:|---:|---:|---|
| Nguyễn Đình Đạt (`DinhDat06`) | PM | 96 | 63.33 | 65.97% | Tối ưu |
| Khuất Duy Sơn (`SonKhuat080706`) | BA | 96 | 70.16 | 73.08% | Tối ưu |
| Chu Văn Minh (`minhhihi01`) | Dev/AI | 96 | 178.67 | 186.11% | **Quá tải** |
| Đỗ Mạnh Hùng (`glitchez1761`) | QA/PMO | 96 | 33.83 | 35.24% | Dư tải |
| **Tổng nhóm** |  | **384** | **345.99\*** | **90.10%\*** | **Cần cân bằng tải (Minh > 100%)** |

`Utilization = E được giao / Available Hours × 100%`. Mức `35.24%` thuộc Dư tải (`< 60%`); `65.97%` và `73.08%` thuộc Tối ưu (`60%–85%`); `186.11%` thuộc Quá tải (`> 100%`). Tổng từng người có thể lệch `0.01 giờ` so với `346.00` do cộng các E đã làm tròn hai chữ số trong bảng PERT.

| Kiểm tra giới hạn | Kết quả |
|---|---:|
| Capacity nhóm trong 8 tuần (`16 giờ/tuần/người`) | 384.00 giờ |
| Demand E trước dự phòng | 346.00 giờ |
| Chênh lệch capacity trước dự phòng | **+38.00 giờ (Đủ tải)** |
| Demand gồm dự phòng 15% | 397.90 giờ |
| Chênh lệch nếu dùng hết dự phòng | -13.90 giờ (Quản trị bằng quỹ dự phòng) |

---

## 3. Phương án cân bằng tải (Resource Smoothing) và bảng Sau cân bằng

Để xử lý tình trạng quá tải của **Chu Văn Minh (`186.11%`)** và dư tải của **Đỗ Mạnh Hùng (`35.24%`)**, nhóm thực hiện **Resource Smoothing** — điều chuyển một số gói WBS phù hợp năng lực từ `minhhihi01` sang `glitchez1761`, `DinhDat06` và `SonKhuat080706` (giữ nguyên Acceptance Criteria và Out-of-Scope):

- **Chuyển sang Đỗ Mạnh Hùng (`glitchez1761`) (`+50.33 giờ`):** `#24` (`4.1.1`: `6.33h`), `#25` (`4.1.2`: `4.50h`), `#18` (`3.1.2`: `9.00h`), `#23` (`3.3.3`: `9.00h`), `#16` (`2.3.2`: `8.33h`), `#29` (`4.3.2`: `9.00h`), `#31` (`5.1.2`: `+4.17h`).
- **Chuyển sang Nguyễn Đình Đạt (`DinhDat06`) (`+19.00 giờ`):** `#12` (`2.1.2`: `8.67h`), `#26` (`4.2.1`: `10.33h`).
- **Chuyển sang Khuất Duy Sơn (`SonKhuat080706`) (`+17.34 giờ`):** `#15` (`2.3.1`: `8.67h`), `#17` (`3.1.1`: `8.67h`).
- **Chu Văn Minh (`minhhihi01`) giữ lại phần lõi AI & API (`92.00 giờ`):** `#6` (`1.2.2`), `#19` (`3.2.1`), `#20` (`3.2.2`), `#21` (`3.3.1`), `#22` (`3.3.2`), `#27` (`4.2.2`).

### Bảng so sánh Trước – Sau cân bằng

| Thành viên | Vai trò | Available Hours | E trước (giờ) | Utilization trước | **E sau cân bằng (giờ)** | **Utilization sau** | Trạng thái sau |
|---|---|---:|---:|---:|---:|---:|---|
| Nguyễn Đình Đạt (`DinhDat06`) | PM | 96 | 63.33 | 65.97% | **82.33** | **85.76%** | Cận biên (Đạt ≤ 100%) |
| Khuất Duy Sơn (`SonKhuat080706`) | BA | 96 | 70.16 | 73.08% | **87.50** | **91.15%** | Cận biên (Đạt ≤ 100%) |
| Chu Văn Minh (`minhhihi01`) | Dev/AI | 96 | 178.67 | 186.11% | **92.00** | **95.83%** | Cận biên (Đạt ≤ 100%) |
| Đỗ Mạnh Hùng (`glitchez1761`) | QA/PMO | 96 | 33.83 | 35.24% | **84.16** | **87.67%** | Cận biên (Đạt ≤ 100%) |
| **Tổng nhóm** |  | **384** | **345.99\*** | **90.10%\*** | **345.99\*** | **90.10%\*** | **Khả thi (Chênh lệch 10.07% ≤ 20%)** |

> **Kết quả:** Không còn thành viên nào quá tải (`100%` đều `≤ 95.83%`); chênh lệch `Utilization %` giữa người cao nhất (`95.83%`) và thấp nhất (`85.76%`) là **10.07%** (đạt chuẩn `≤ 20%`).

---

## 4. Skill Gap, SPOF và phương án dự phòng

| WBS / năng lực trọng yếu | Bằng chứng kỹ năng hiện có | Skill Gap / SPOF cần quản lý | Phương án dự phòng |
|---|---|---|---|
| 3.1–3.3: dữ liệu, đặc trưng, huấn luyện và đánh giá mô hình | Minh mức 4 ở Python/ML; Sơn mức 3 ở dữ liệu; Hùng & Đạt mức 2. | Chuỗi ML cốt lõi tập trung ở Minh (SPOF). | Pair Work Minh–Hùng cho làm sạch/chia tập & đánh giá (`3.1.2`, `3.3.3`); Sơn hỗ trợ thu thập nguồn mở (`3.1.1`). |
| 4.2–4.3: Backend/API và tích hợp đầu-cuối | Minh mức 4 ở hệ thống/backend; các thành viên khác mức 2. | Năng lực FastAPI tập trung ở Minh. | Viết hướng dẫn chạy và hợp đồng API; Hùng phụ trách tích hợp & test luồng đầu-cuối (`4.3.2`). |
| 4.3.1: Web UI | Sơn mức 3 về Frontend/Web UI. | Cần hỗ trợ khi ghép API. | Sơn phụ trách Web UI; Minh review điểm kết nối API. |
| 5.1–5.3: QA, kiểm thử và báo cáo | Hùng mức 4 ở kiểm thử/QA. | Đầu mối QA chính ở Hùng. | Pair Work Hùng–Sơn cho kịch bản kiểm thử; Hùng–Minh cho sửa lỗi hồi quy. |
| 1.3 và 6.x: điều phối, báo cáo, bàn giao | Đạt mức 4 về quản lý dự án. | Quyết định tiến độ & bàn giao tập trung ở PM. | Hùng duy trì Change Log/checklist; BA rà soát nội dung. |

---

## 5. Đánh giá tính khả thi

| Hạng mục cần đánh giá | Kết luận hiện tại | Minh chứng và điều kiện |
|---|---|---|
| Nguồn dataset, quyền tải và giấy phép | **Khả thi** | Dùng nguồn công khai miễn phí (PhishTank, OpenPhish, Tranco, Kaggle) với mục tiêu tối thiểu 10.000 mẫu có nhãn. |
| Máy tính, RAM/GPU/VRAM và huấn luyện | **Khả thi** | Chạy thử pipeline Scikit-learn trên CPU máy cá nhân; dùng Google Colab/Kaggle miễn phí nếu cần GPU. |
| API, hosting và ngân sách | **Khả thi** | Ngân sách `0 VNĐ`, dùng 100% thư viện mã nguồn mở (Python, FastAPI, Scikit-learn) và demo cục bộ. |
| Tiến độ và nhân lực tổng thể | **Khả thi sau cân bằng** | Tổng `346.00 giờ` nằm trong capacity `384.00 giờ` (8 tuần × 16 giờ/tuần × 0.75); không còn thành viên nào `> 100%`. |

---

## 6. Kết luận

1. Với quỹ thời gian thực tế `16 giờ/tuần/người` (`384 giờ` toàn nhóm) và phương án **Resource Smoothing** trên, cả 4 thành viên đều đạt `Utilization ≤ 95.83%` với độ chênh lệch `10.07%` (`≤ 20%`).
2. Các bước tiếp theo: cập nhật lại `Assignee` và `Estimate` lên **GitHub Project #3** cho khớp bảng Sau cân bằng, và đảm bảo 4/4 thành viên có commit `[task03]` trên nhánh `nhom6-66httt2`.
