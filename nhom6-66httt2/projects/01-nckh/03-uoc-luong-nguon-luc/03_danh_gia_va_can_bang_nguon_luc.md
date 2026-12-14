# 03. Đánh Giá Và Cân Bằng Nguồn Lực

## 1. Cơ sở đánh giá

- **Dự án:** Ứng dụng AI phát hiện URL và website lừa đảo (Phishing), nhóm `nhom6-66httt2`.
- **Thời lượng baseline:** 8 tuần; thời gian rảnh tạm tính 6 giờ/người/tuần; Focus Factor `0.75`.
- **Capacity mỗi người:** `8 × 6 × 0.75 = 36 giờ`; tổng capacity nhóm là `144 giờ`.
- **Demand:** tổng E Bottom-Up của 38 gói WBS cấp 3 là `346.00 giờ`, chưa gồm Contingency Reserve 15% (`51.90 giờ`). Demand kế hoạch gồm dự phòng là `397.90 giờ`.
- **Nguồn đối chiếu:** [Bảng PERT WBS](./02_bang_uoc_luong_pert_wbs.md), [Cơ cấu và năng lực nguồn lực](./01_co_cau_va_nang_luc_nguon_luc.md), [Tuyên bố phạm vi](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [Bảng ánh xạ WBS-Issues](../02-github-projects/02_bang_anh_xa_wbs_issues.md).

Các giờ rảnh, Focus Factor và điểm kỹ năng hiện là giả định trong tài liệu nguồn, chưa được từng thành viên xác nhận bằng lịch học/thi, lịch cá nhân hoặc tự đánh giá kỹ năng. Kết quả dưới đây là phân tích trên baseline giả định, không phải timesheet thực tế.

## 2. Capacity và Demand trước cân bằng

Demand dưới đây phân bổ E theo người phụ trách ghi trong bảng PERT. Với gói có nhiều người phụ trách, E của gói được chia đều giữa các tên để không đếm trùng tổng effort; cách chia này là giả định phân tích và cần được xác nhận cùng người nhận trách nhiệm chính.

| Thành viên | Vai trò | Available Hours | E được giao trước cân bằng | Utilization | Trạng thái |
|---|---|---:|---:|---:|---|
| Nguyễn Đình Đạt (`DinhDat06`) | PM | 36 | 63.33 | 175.92% | Quá tải |
| Khuất Duy Sơn (`SonKhuat080706`) | BA | 36 | 70.16 | 194.89% | Quá tải |
| Chu Văn Minh (`minhhihi01`) | Dev/AI | 36 | 178.67 | 496.31% | Quá tải |
| Đỗ Mạnh Hùng (`glitchez1761`) | QA/PMO | 36 | 33.83 | 93.97% | Cận biên |
| **Tổng nhóm** |  | **144** | **345.99*** | **240.27%*** | **Không khả thi trong capacity hiện tại** |

`Utilization = E được giao / Available Hours × 100%`. Mức 93.97% thuộc Cận biên; mức trên 100% thuộc Quá tải. Tổng từng người có thể lệch `0.01 giờ` so với 346.00 do cộng các E đã làm tròn hai chữ số trong bảng PERT.

### Kết luận về khả năng cân bằng trong 8 tuần

Không thể tạo một bảng “sau cân bằng” đạt utilization tối đa 100% chỉ bằng điều chuyển công việc: tổng E `346 giờ` đã lớn hơn tổng capacity `144 giờ` khoảng `202 giờ` trước khi tính dự phòng. Kể cả phân chia toàn bộ effort hoàn hảo và đồng đều, mỗi người vẫn nhận trung bình `86.50 giờ`, tương đương `240.28%` capacity 8 tuần. Vì vậy không ghi nhận một phương án Resource Smoothing giả tạo là đã giải quyết quá tải.

| Thành viên | E trước (giờ) | Utilization trước | E sau nếu chia đều lý tưởng (giờ) | Utilization sau | Chênh lệch E lý thuyết |
|---|---:|---:|---:|---:|---:|
| Nguyễn Đình Đạt | 63.33 | 175.92% | 86.50 | 240.28% | +23.17 |
| Khuất Duy Sơn | 70.16 | 194.89% | 86.50 | 240.28% | +16.34 |
| Chu Văn Minh | 178.67 | 496.31% | 86.50 | 240.28% | -92.17 |
| Đỗ Mạnh Hùng | 33.83 | 93.97% | 86.50 | 240.28% | +52.67 |
| **Tổng nhóm** | **345.99*** | **240.27%*** | **346.00** | **240.28%** | **xấp xỉ 0** |

“Sau” trong bảng là phép chia đều lý thuyết, không phải phân công đã duyệt hoặc khả thi. Mỗi người vẫn vượt 100%; chênh lệch `0.01 giờ` ở dòng tổng là do làm tròn E và các mức chuyển giao.

| Kiểm tra giới hạn | Kết quả |
|---|---:|
| Capacity nhóm trong 8 tuần | 144 giờ |
| Demand E trước dự phòng | 346 giờ |
| Thiếu capacity trước dự phòng | 202 giờ |
| Demand gồm dự phòng 15% | 397.90 giờ |
| Thiếu capacity nếu tính cả dự phòng | 253.90 giờ |
| Giờ rảnh cần có bình quân mỗi người mỗi tuần để hoàn thành E trong 8 tuần, chưa dự phòng | 14.42 giờ/tuần |
| Giờ rảnh cần có bình quân mỗi người mỗi tuần để hoàn thành E và dự phòng trong 8 tuần | 16.58 giờ/tuần |
| Thời lượng tối thiểu nếu giữ 6 giờ rảnh/tuần/người và chia đều lý tưởng, chưa dự phòng | 19.22 tuần |
| Thời lượng tối thiểu nếu tính cả dự phòng 15% và chia đều lý tưởng | 22.11 tuần |

Các con số 19.22 và 22.11 tuần là cận dưới toán học, chưa tính phụ thuộc WBS, thời gian chờ, lịch học/thi hoặc người có kỹ năng phù hợp. Mốc 8 tuần là ràng buộc trong hồ sơ phạm vi; kéo dài dự án hoặc đổi phân công Responsible phải được nhóm phê duyệt và báo giảng viên theo quy trình Change Request, không tự sửa baseline.

## 3. Phương án cân bằng và quyết định cần có

**Trạng thái:** Chưa có phương án sau cân bằng được xác nhận. Đây là blocker về baseline capacity/demand, không phải lý do để giảm tiêu chí nghiệm thu, loại WBS In-Scope, bỏ dự phòng hoặc tự thêm người ngoài nhóm.

Phép chia đều chỉ để minh họa giới hạn sẽ cần điều chuyển khoảng 92.2 giờ khỏi Minh: Đạt tăng 23.17 giờ, Sơn tăng 16.34 giờ và Hùng tăng 52.67 giờ; khi đó mỗi người vẫn có 86.50 giờ (240.28%). Đây không phải phân công đề xuất để áp dụng vì vẫn vượt capacity và chưa xét kỹ năng/phụ thuộc.

| Bước xử lý đề xuất | Kỹ thuật / người thực hiện | Điều kiện và lưu vết |
|---|---|---|
| 1. Xác minh capacity thật | Từng thành viên báo giờ rảnh theo tuần, gồm tuần thi và việc cá nhân; PM tổng hợp. | Cập nhật lại Available Hours và tính lại utilization. Không dùng mặc định 6 giờ nếu lịch thực tế khác. |
| 2. Rà soát estimate có căn cứ | Người phụ trách từng WBS cùng Dev/AI, BA và QA kiểm tra O/M/P, Basis of Estimates và phần việc bị tính trùng. | Chỉ sửa E nếu có căn cứ khối lượng/phạm vi; ghi lý do và duyệt theo nhóm. Không cắt estimate chỉ để đưa utilization xuống dưới 100%. |
| 3. Chọn hướng xử lý | Nhóm 4/4 đánh giá: tăng capacity thực tế nếu thành viên xác nhận; hoặc lập Change Request xin dời mốc nếu capacity không đổi. | Dời mốc cuối/đổi baseline 8 tuần cần xin ý kiến GVHD theo quy trình hiện hành. Chưa có quyết định thì giữ trạng thái “chưa cân bằng”. |
| 4. Điều chuyển có kiểm soát | Resource Smoothing chỉ áp dụng sau khi có capacity khả thi: chuyển từng gói phù hợp kỹ năng, giữ nguyên Acceptance Criteria và Out-of-Scope. | Ghi WBS/Issue, E trước-sau, người nhận, lý do, ngày duyệt và người duyệt trong Issue/Project và Change Log. |
| 5. Đồng bộ GitHub Project | PM và người phụ trách cập nhật Estimate, Assignee khi đổi Responsible, Start Date và Target Date sau khi duyệt. | Tài liệu Task 02 hiện ghi ma trận ánh xạ 25/38 WBS và Estimate/Start Date/Target Date chưa nhập; cần đối chiếu, bổ sung Issue còn thiếu và xác minh Project fields trước khi tuyên bố đồng bộ. |

Không thể đề xuất ngày thay đổi cụ thể từ các tài liệu hiện có: Start Date/Target Date trên Project chưa được ghi nhận trong ma trận, còn 13/38 mã WBS chưa có Issue tương ứng theo tài liệu Task 02. Chưa có thay đổi assignee, ngày hoặc Project field nào được áp dụng trong báo cáo này.

## 4. Skill Gap, SPOF và phương án dự phòng

Ma trận kỹ năng trong [tài liệu cơ cấu nguồn lực](./01_co_cau_va_nang_luc_nguon_luc.md) mới là đánh giá sơ bộ theo vai trò, chưa phải tự chấm có minh chứng. Để đánh giá sơ bộ, mức 4 được xem là có thể tự thực hiện và hỗ trợ người khác; các công việc chuyên môn trọng yếu cần người backup được hướng dẫn và ghép cặp trước khi nhận độc lập.

| WBS / năng lực trọng yếu | Bằng chứng kỹ năng hiện có | Skill Gap / SPOF cần quản lý | Phương án dự phòng |
|---|---|---|---|
| 3.1–3.3: dữ liệu, đặc trưng, huấn luyện và đánh giá mô hình | Minh được chấm 4 ở Python/ML và xử lý dữ liệu; các thành viên còn lại ở mức 2–3. | Minh là người duy nhất được chấm mức 4; chuỗi dữ liệu/ML có SPOF và đang mang 178.67 giờ theo phân bổ PERT. | Pair Work Minh–Hùng cho kiểm tra dữ liệu, chia tập và kết quả thử nghiệm; Minh–Sơn/Đạt cho tài liệu hóa và rà soát. Backup chỉ nhận việc sau hướng dẫn và xác nhận năng lực. |
| 4.2–4.3: Backend/API và tích hợp đầu-cuối | Minh có mức 4 ở hệ thống/backend theo phân công; các thành viên còn lại có mức 2. | Năng lực API/tích hợp tập trung tại một người; thiếu backup kỹ thuật độc lập. | Viết hướng dẫn chạy và hợp đồng API; pair review với Hùng hoặc Sơn; thực hiện một lượt chạy lại bởi backup trước nghiệm thu. |
| 4.3.1: Web UI | Sơn được chấm 3 về Frontend/Web UI; đây là mức làm được với hỗ trợ. | Có khoảng trống nếu cần tự xử lý tích hợp UI/API phức tạp. | Sơn phụ trách UI theo phạm vi; Minh review điểm tích hợp; dùng phương án UI đơn giản trong phạm vi thay vì thêm framework/phạm vi mới. |
| 5.1–5.3: QA, kiểm thử và báo cáo | Hùng được chấm 4 ở kiểm thử/QA; thành viên khác ở mức 2–3. | Hùng là đầu mối QA/PMO duy nhất; tải hiện tại 33.83/36 giờ, cận biên, nên phát sinh lỗi có thể làm quá tải. | Pair Work Hùng–Sơn cho ca kiểm thử/biên bản; Hùng–Minh cho lỗi kỹ thuật và kiểm thử hồi quy. Chốt phạm vi backup sau khi xác minh capacity. |
| 1.3 và 6.x: điều phối, báo cáo, bàn giao | Đạt có mức 4 về quản lý dự án; RACI giao PM các trách nhiệm điều phối và tổng hợp. | Các quyết định tiến độ và bàn giao tập trung ở PM; rủi ro gián đoạn nếu PM không sẵn sàng. | Hùng duy trì Change Log/checklist, BA rà soát nội dung; PM phê duyệt theo quyền hạn, không chuyển thẩm quyền A nếu chưa thống nhất. |

Số giờ đào tạo/Pair Work **chưa được định lượng** trong tài liệu Skill Matrix hoặc Basis of Estimates. Trước khi chốt baseline, nhóm cần ước lượng phần học/hướng dẫn gắn với từng WBS và đưa vào E liên quan; không coi giờ đào tạo là miễn phí ngoài capacity hoặc cộng trùng thành một Issue mới. Các cặp trên là phương án dự phòng cần xác nhận, không khẳng định thành viên đã nhận hoặc hoàn tất đào tạo.

## 5. Đánh giá tính khả thi

| Hạng mục cần đánh giá | Kết luận hiện tại | Minh chứng và điều kiện |
|---|---|---|
| Nguồn dataset, quyền tải và giấy phép | **Chưa đủ căn cứ kết luận khả thi.** | Tuyên bố phạm vi nêu PhishTank, OpenPhish, Tranco/Alexa và Kaggle như nguồn dự kiến; chưa chốt dataset cụ thể, phiên bản, giấy phép/điều khoản hoặc đường dẫn tải. Mục tiêu là tối thiểu 10.000 URL có nhãn. Chỉ đưa nguồn vào baseline sau khi lưu nguồn, ngày truy cập và điều khoản sử dụng; nếu không có nguồn hợp pháp phù hợp thì phần thí nghiệm phụ thuộc dữ liệu chưa khả thi. |
| Số mẫu có nhãn và công sức chuẩn bị | **Chưa xác nhận.** | Mục tiêu 10.000 mẫu có trong tiêu chí nghiệm thu; tài liệu hiện chưa có thống kê mẫu thực tải, tỷ lệ nhãn, mẫu trùng hoặc giờ làm sạch thực tế. Đối chiếu kết quả WBS 3.1.1–3.1.2 và Issue #17–#18 trước khi xác nhận. |
| Máy tính, RAM/GPU/VRAM và huấn luyện | **Chưa xác nhận năng lực phần cứng.** | Tài liệu nguồn chưa ghi cấu hình thực tế từng máy hoặc kết quả chạy thử. Máy cá nhân/Colab miễn phí mới là phương án dự kiến, không bảo đảm GPU, VRAM, thời lượng phiên hay hạn mức. Chạy thử pipeline nhỏ trên CPU với mô hình Scikit-learn; chỉ dùng GPU khi thành viên xác minh quyền truy cập và benchmark. |
| API, hosting và ngân sách | **Khả thi có điều kiện trong phạm vi prototype cục bộ.** | Ràng buộc ngân sách tiền mặt là 0 VNĐ; không có API trả phí/hosting trả phí trong baseline. Dùng thư viện miễn phí/mã nguồn mở và chạy demo cục bộ; mọi chi phí phát sinh cần Change Request và phê duyệt trước. |
| Hết quota Cloud hoặc dịch vụ miễn phí | **Có phương án thay thế kỹ thuật, chưa xác minh thực nghiệm.** | Chuyển sang chạy CPU với mô hình nhẹ, giảm batch/độ phức tạp huấn luyện và demo cục bộ; điều này không được làm giảm tiêu chí nghiệm thu. Với dữ liệu, chỉ thay bằng nguồn công khai khác sau khi xác nhận giấy phép và chất lượng nhãn. Chưa có tài khoản/quota hoặc dataset thay thế được xác nhận nên phương án chưa thể coi là sẵn sàng. |
| Tiến độ và nhân lực tổng thể | **Không khả thi theo capacity giả định hiện tại.** | 346 giờ E (397.90 giờ gồm dự phòng) so với 144 giờ khả dụng trong 8 tuần. Cần xác minh lại giờ rảnh, estimate và/hoặc xin phê duyệt đổi tiến độ; không thể khẳng định đã cân bằng nếu chưa xử lý chênh lệch này. |

## 6. Kết luận và tiêu chí đóng phần đánh giá

1. Baseline giả định hiện tại có ba thành viên quá tải; Minh là SPOF tiềm tàng ở phần dữ liệu/ML/backend. Hùng ở mức cận biên, không có capacity đủ để nhận khối lượng lớn từ Minh.
2. Với tổng demand lớn hơn capacity nhóm, Resource Leveling/Smoothing bằng điều chuyển đơn thuần không thể đạt điều kiện utilization không quá 100%. Chưa xác nhận cân bằng tải sau điều chỉnh.
3. Chưa đủ bằng chứng để xác nhận tính khả thi cuối cùng về giấy phép dataset, 10.000 mẫu, cấu hình máy/GPU và hạn mức dịch vụ miễn phí.
4. Chỉ khóa bảng trước/sau, cập nhật GitHub Project và đánh dấu checklist đạt sau khi nhóm xác nhận capacity thật, rà lại PERT, chốt quyết định tiến độ và cập nhật đủ Issue/Estimate/Start Date/Target Date. Giữ nguyên Acceptance Criteria và Out-of-Scope.
