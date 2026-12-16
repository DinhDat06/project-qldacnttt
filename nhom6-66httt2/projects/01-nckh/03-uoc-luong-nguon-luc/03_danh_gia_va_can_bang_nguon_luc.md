# 03. Đánh Giá Và Cân Bằng Nguồn Lực

## 1. Cơ sở đánh giá

- **Dự án:** Ứng dụng AI phát hiện URL và website lừa đảo (Phishing), nhóm `nhom6-66httt2`.
- **Thời lượng baseline:** 8 tuần; nhóm thống nhất tạm dùng **16 giờ rảnh/người/tuần** sau khi trừ lịch học/thi; từng thành viên cần xác nhận lại lịch thực tế. Focus Factor `0.75`.
- **Capacity mỗi người:** `8 × 16 × 0.75 = 96 giờ`; tổng capacity nhóm là `384 giờ`.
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
| Capacity nhóm trong 8 tuần (`16 giờ/tuần/người`) | 384.00 giờ |
| Demand E trước dự phòng | 346.00 giờ |
| Chênh lệch capacity trước dự phòng | **+38.00 giờ (Đủ tải)** |
| Demand gồm dự phòng 15% | 397.90 giờ |
| Capacity còn lại sau E baseline | 38.00 giờ |
| Phần dự phòng 15% chưa có capacity bao phủ nếu dùng hết | 13.90 giờ |

---

## 3. Phương án cân bằng tải (Resource Smoothing) và bảng Sau cân bằng

Để xử lý tình trạng quá tải của **Chu Văn Minh (`186.11%`)** và dư tải của **Đỗ Mạnh Hùng (`35.24%`)**, tài liệu ghi nhận phương án **Resource Smoothing đề xuất** — điều chuyển một số gói WBS từ `minhhihi01` sang `glitchez1761`, `DinhDat06` và `SonKhuat080706`, giữ nguyên Acceptance Criteria và Out-of-Scope. Phương án mới được phản ánh trong cột người phụ trách của PERT nhưng **chưa được xác nhận là đã cập nhật trên GitHub Project**.

- **Chuyển sang Đỗ Mạnh Hùng (`glitchez1761`) (`+50.33 giờ`):** `#24` (`4.1.1`: `6.33h`), `#25` (`4.1.2`: `4.50h`), `#18` (`3.1.2`: `9.00h`), `#23` (`3.3.3`: `9.00h`), `#16` (`2.3.2`: `8.33h`), `#29` (`4.3.2`: `9.00h`), `#31` (`5.1.2`: `+4.17h`).
- **Chuyển sang Nguyễn Đình Đạt (`DinhDat06`) (`+19.00 giờ`):** `#12` (`2.1.2`: `8.67h`), `#26` (`4.2.1`: `10.33h`).
- **Chuyển sang Khuất Duy Sơn (`SonKhuat080706`) (`+17.34 giờ`):** `#15` (`2.3.1`: `8.67h`), `#17` (`3.1.1`: `8.67h`).
- **Chu Văn Minh (`minhhihi01`) giữ lại phần lõi AI & API (`92.00 giờ`):** `#6` (`1.2.2`), `#19` (`3.2.1`), `#20` (`3.2.2`), `#21` (`3.3.1`), `#22` (`3.3.2`), `#27` (`4.2.2`).

### Bảng so sánh Trước – Sau cân bằng

Phân công trước đây khớp với PERT trước khi thay đổi; phân công “sau” là kế hoạch tính toán. E của các gói có nhiều người phụ trách được chia đều giữa assignees để tổng E không bị đếm trùng. Đây là giả định phân bổ cần nhóm duyệt.

| Thành viên | Vai trò | Available Hours | E trước (giờ) | Utilization trước | **E sau cân bằng (giờ)** | **Utilization sau** | Trạng thái sau |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| Nguyễn Đình Đạt (`DinhDat06`) | PM | 96 | 63.33 | 65.97% | **82.33** | **85.76%** | Cận biên (Đạt ≤ 100%) |
| Khuất Duy Sơn (`SonKhuat080706`) | BA | 96 | 70.16 | 73.08% | **87.50** | **91.15%** | Cận biên (Đạt ≤ 100%) |
| Chu Văn Minh (`minhhihi01`) | Dev/AI | 96 | 178.67 | 186.11% | **92.00** | **95.83%** | Cận biên (Đạt ≤ 100%) |
| Đỗ Mạnh Hùng (`glitchez1761`) | QA/PMO | 96 | 33.83 | 35.24% | **84.16** | **87.67%** | Cận biên (Đạt ≤ 100%) |
| **Tổng nhóm** | | **384** | **345.99\*** | **90.10%\*** | **345.99\*** | **90.10%\*** | **Kế hoạch đề xuất; cần duyệt và đồng bộ** |

> **Kết quả tính toán:** Với E baseline chưa gồm dự phòng, không thành viên nào vượt 100%; mức cao nhất `95.83%`, thấp nhất `85.76%`, chênh lệch **10.07 điểm phần trăm** (đạt khuyến nghị `≤ 20` điểm). Đây chưa phải xác nhận phân công thực tế vì RACI và Project assignees còn phải đồng bộ.

**Điều kiện trước khi áp dụng:** So sánh PERT mới với RACI Task 01 hiện còn khác Responsible tại 15 mã WBS đã liệt kê trong [bảng PERT](./02_bang_uoc_luong_pert_wbs.md). Nhóm cần duyệt điều chỉnh RACI/CR phù hợp, sau đó mới đổi Assignee/Estimate và ngày trên Project. Không coi danh sách điều chuyển bên trên là thay đổi đã được thực thi. Dự phòng `51.90 giờ` là buffer riêng; nếu dùng hết, tổng effort `397.90 giờ` vượt capacity nhóm `384 giờ` `13.90 giờ`, nên cần tăng capacity hoặc điều chỉnh lịch được duyệt, không thể ghi là đã nằm trong capacity.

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

| Hạng mục cần đánh giá | Kết luận hiện tại | Minh chứng và điều kiện |
| --- | --- | --- |
| Nguồn dataset, quyền tải và giấy phép | **Chưa đủ minh chứng để kết luận.** | Tài liệu phạm vi liệt kê các nguồn dự kiến và mục tiêu tối thiểu 10.000 mẫu; chưa ghi dataset/phiên bản đã chọn, số mẫu tải được hay giấy phép cụ thể. Chỉ xác nhận khả thi sau khi lưu URL nguồn, ngày truy cập, điều khoản và số mẫu có nhãn. |
| Số mẫu có nhãn và công sức chuẩn bị | **Chưa xác nhận.** | Đối chiếu kết quả WBS 3.1.1–3.1.2/Issue #17–#18; repository chưa có bằng chứng về số mẫu thực thu thập, tỷ lệ nhãn, trùng lặp hoặc khối lượng làm sạch hoàn tất. |
| Máy tính, RAM/GPU/VRAM và huấn luyện | **Khả thi có điều kiện, chưa xác minh.** | Chưa có cấu hình máy của thành viên hay log benchmark. Ưu tiên chạy thử pipeline Scikit-learn trên CPU; Colab/Kaggle miễn phí chỉ là dự phòng đến khi xác minh quota, thời lượng và VRAM. |
| API, hosting và ngân sách | **Khả thi có điều kiện trong baseline chi phí.** | Scope giới hạn chi phí tiền mặt 0 VNĐ; Python/FastAPI/Scikit-learn mã nguồn mở và demo cục bộ phù hợp giả định. Không dùng API/hosting trả phí nếu chưa được duyệt; chưa có bằng chứng triển khai/test thực tế. |
| Tiến độ, capacity và dự phòng | **E baseline khả thi có điều kiện; dự phòng đầy đủ chưa được bao phủ.** | E `346.00 giờ` nhỏ hơn capacity `384.00 giờ` theo giả định 16 giờ/tuần/người. Phương án phân bổ mới đạt tải `85.76%–95.83%` trên giấy; cần xác nhận capacity cá nhân, duyệt thay đổi RACI và đồng bộ Project. Nếu dùng hết reserve, `397.90 giờ` vượt capacity `13.90 giờ`. |

---

## 6. Kết luận

1. Theo capacity nhóm thống nhất tạm thời, E baseline `346.00 giờ` có thể nằm trong `384.00 giờ`; phương án phân bổ đề xuất cho utilization `85.76%–95.83%`, chênh lệch `10.07` điểm phần trăm.
2. Phương án chưa phải baseline được phê duyệt: còn 15 mã WBS cần đối chiếu RACI, giờ rảnh cá nhân và giờ đào tạo/Pair Work cần xác nhận; Estimate/Assignee/Start Date/Target Date trên Project cũng chưa được chứng minh là đã đồng bộ.
3. Nếu contingency reserve `51.90 giờ` được dùng hết, cần bổ sung `13.90 giờ` capacity hoặc điều chỉnh lịch có phê duyệt. Tính khả thi về dataset và phần cứng vẫn là kết luận có điều kiện cho đến khi có bằng chứng cụ thể.
