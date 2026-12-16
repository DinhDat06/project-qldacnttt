# 02. Bảng Ước Lượng PERT WBS

## 1. Mục đích và cơ sở

Tài liệu áp dụng Bottom-Up và PERT ba điểm cho 38 gói WBS cấp 3 thuộc phạm vi dự án. Mỗi mã WBS được ánh xạ tới một GitHub Issue; Issue #4 là CR-01 đã bị từ chối vì Out-of-Scope nên không được ước lượng. Danh mục WBS và mô tả công việc lấy từ [Từ điển WBS](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md); đối chiếu mã Issue tại [Bảng ánh xạ WBS-Issues](../02-github-projects/02_bang_anh_xa_wbs_issues.md) và nội dung Issue trên GitHub.

Đây là ước lượng kế hoạch ban đầu theo mô tả deliverable, tiêu chí nghiệm thu và độ bất định dự kiến, không phải số giờ đã ghi nhận. Với Issue có Estimate bằng giờ, lấy Estimate đó làm M; với Issue không có Estimate, M là đánh giá chuyên gia sơ bộ theo khối lượng mô tả. O/P phản ánh kịch bản thuận lợi/bất lợi, không có dữ liệu lịch sử để hiệu chuẩn. Cần nhóm rà soát trước khi dùng làm baseline hoặc ghi vào Project fields.

Đơn vị effort là giờ công (person-hours), không phải thời lượng lịch. Các Issue ghi ngày hoặc ngày công không có số giờ effort không được tự đổi thành giờ; ví dụ Issue #16 ghi “4 ngày” nên không dùng con số đó làm effort.

**Lưu ý đối chiếu:** ma trận Task 02 hiện lưu trong repository ghi nhận 25/38 Issue, còn danh sách GitHub Issues hiện tại có 38 Issue WBS (#1–#3 và #5–#39; #4 là CR-01). Bảng dưới đây đối chiếu lại danh sách hiện tại theo mã WBS trong tiêu đề Issue; nhóm cần đồng bộ lại ma trận Task 02 trước khi nộp để tránh hai tài liệu mâu thuẫn.

## 2. Quy tắc tính và ngưỡng cảnh báo (Quy ước PERT)

- **Công thức PERT 3 điểm** (đơn vị: giờ công / `person-hours`, thỏa mãn $0 < O \le M \le P$):
  - Giá trị kỳ vọng: $E_i = \frac{O_i + 4M_i + P_i}{6}$
  - Độ lệch chuẩn: $\sigma_i = \frac{P_i - O_i}{6}$
  - Phương sai: $V_i = \sigma_i^2 = \left(\frac{P_i - O_i}{6}\right)^2$
- **Tổng hợp Bottom-Up & Khoảng tin cậy:**
  - Tổng nỗ lực cơ sở: $E_{\text{tổng}} = \sum_{i=1}^{n} E_i$
  - Độ lệch chuẩn hợp nhất: $\sigma_{\text{tổng}} = \sqrt{\sum_{i=1}^{n} V_i}$ *(cộng phương sai trước khi khai căn, không cộng tuyến tính $\sigma_i$)*.
  - Khoảng tin cậy: `68.26%` ($E_{\text{tổng}} \pm 1\sigma_{\text{tổng}}$), `95.45%` ($E_{\text{tổng}} \pm 2\sigma_{\text{tổng}}$), `99.73%` ($E_{\text{tổng}} \pm 3\sigma_{\text{tổng}}$).
- **Quy tắc làm tròn:** Giữ tối thiểu **2 chữ số thập phân** trong bảng PERT; khi đồng bộ lên trường `Estimate` của GitHub Projects giữ nguyên 2 chữ số thập phân (hoặc làm tròn 0.5h nếu cần và ghi chú rõ).
- **Ngưỡng cảnh báo rủi ro:**
  - **Cao:** $\sigma_i \ge 2.00$ giờ hoặc $P_i - O_i \ge 12$ giờ.
  - **Trung bình:** $1.33 \le \sigma_i < 2.00$ giờ.
  - **Thấp:** $\sigma_i < 1.33$ giờ.
- Các Estimate hiện có trong mô tả Issue được dùng làm M khi có đơn vị giờ; không đồng nghĩa Estimate field trên GitHub Project đã được cập nhật.
- Ước lượng gồm toàn bộ effort thực hiện gói, kể cả Issue đã đóng; không phải effort còn lại.
- Công việc ẩn được bao gồm trong gói phù hợp, không tạo thêm WBS/Issue: họp và điều phối ở 1.3.3; làm sạch dữ liệu ở 3.1.2; tích hợp ở 4.3.2; kiểm thử ở 5.1–5.2; sửa lỗi và kiểm thử lại ở 5.3.1; báo cáo ở 6.1.1; slide/demo ở 6.2.1.
- Issue #39 mang mã WBS-6.1.1 và tên “Hoàn thiện tài liệu README”, trong khi Từ điển WBS mô tả 6.1.1 là báo cáo tổng kết. Dòng #39 được ánh xạ theo mã trên Issue nhưng cần nhóm xác nhận/đồng bộ tên và deliverable; không tự sửa Issue hay mở rộng phạm vi trong tài liệu này.

## 3. Ước lượng Bottom-Up theo WBS cấp 3

| WBS | Issue | Gói công việc / cơ sở ước lượng (BoE) | Người phụ trách (phân công PERT đề xuất) | O | M | P | E (giờ) | sigma (giờ) | V = sigma^2 | Cảnh báo rủi ro |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| 1.1.1 | [#1](https://github.com/DinhDat06/project-qldacnttt/issues/1) | Tạo nhánh, cấu trúc thư mục và điền `danhsachnhom.md` (4 thành viên, 1 vòng review). | `SonKhuat080706` | 2 | 3 | 5 | 3.17 | 0.50 | 0.25 | Thấp |
| 1.1.2 | [#3](https://github.com/DinhDat06/project-qldacnttt/issues/3) | Soạn `01_tong_quan_va_muc_tieu.md` (6 mục, bảng SMART, 2 vòng rà soát đồng bộ). | `DinhDat06` | 3 | 5 | 8 | 5.17 | 0.83 | 0.69 | Thấp |
| 1.1.3 | [#5](https://github.com/DinhDat06/project-qldacnttt/issues/5) | Phân tích 4 nhóm Stakeholders, mức ảnh hưởng & cơ chế phối hợp (1 bảng, 1 lần duyệt). | `DinhDat06` | 2 | 3 | 5 | 3.17 | 0.50 | 0.25 | Thấp |
| 1.2.1 | [#2](https://github.com/DinhDat06/project-qldacnttt/issues/2) | Soạn `02_tuyen_bo_pham_vi.md` (6 deliverables, 4 nhóm AC, 5 In/Out-of-Scope, 2 vòng duyệt). | `SonKhuat080706` | 4 | 6 | 10 | 6.33 | 1.00 | 1.00 | Thấp |
| 1.2.2 | [#6](https://github.com/DinhDat06/project-qldacnttt/issues/6) | Xây dựng cây WBS 3 cấp & Từ điển WBS cho 38 gói cấp 3 (2 vòng kiểm tra chéo). | `minhhihi01` | 8 | 12 | 18 | 12.33 | 1.67 | 2.78 | Trung bình |
| 1.2.3 | [#7](https://github.com/DinhDat06/project-qldacnttt/issues/7) | Lập ma trận RACI 38 gói WBS + quy trình Change Request (5 bước, 2 vòng duyệt). | `glitchez1761` | 6 | 8 | 12 | 8.33 | 1.00 | 1.00 | Thấp |
| 1.3.1 | [#8](https://github.com/DinhDat06/project-qldacnttt/issues/8) | Lập lịch 8 tuần (4 mốc), phân bổ 38 gói WBS & rà phụ thuộc trên GitHub Project. | `DinhDat06` | 6 | 8 | 12 | 8.33 | 1.00 | 1.00 | Thấp |
| 1.3.2 | [#9](https://github.com/DinhDat06/project-qldacnttt/issues/9) | Lập Risk Register (6–8 rủi ro kỹ thuật/dữ liệu/tiến độ, ma trận tác động & ứng phó). | `glitchez1761` | 4 | 6 | 10 | 6.33 | 1.00 | 1.00 | Thấp |
| 1.3.3 | [#10](https://github.com/DinhDat06/project-qldacnttt/issues/10) | 8 buổi họp tuần (1h/tuần), ghi biên bản/Change Log và 4 lần báo cáo GVHD. | `DinhDat06` | 8 | 12 | 20 | 12.67 | 2.00 | 4.00 | **Cao** |
| 2.1.1 | [#11](https://github.com/DinhDat06/project-qldacnttt/issues/11) | Khảo sát bài toán Phishing và hạn chế phương pháp hiện có (đọc sâu 2 bài báo gốc `1701.07179`, `2205.07411`, 1 tài liệu tổng quan có trích dẫn, 2 vòng rà soát). | `SonKhuat080706` | 8 | 12 | 18 | 12.33 | 1.67 | 2.78 | Trung bình |
| 2.1.2 | [#12](https://github.com/DinhDat06/project-qldacnttt/issues/12) | So sánh 4 mô hình ứng viên (Random Forest, XGBoost, LightGBM, Neural Network) theo 3 tiêu chí dữ liệu/phần cứng/thời gian (1 bảng so sánh, 1 đề xuất, 1 lần duyệt). | `DinhDat06` | 6 | 8 | 14 | 8.67 | 1.33 | 1.78 | Trung bình |
| 2.2.1 | [#13](https://github.com/DinhDat06/project-qldacnttt/issues/13) | Đặc tả yêu cầu chức năng phủ 4 AC (AC04, AC05, AC06, AC08), 4 dạng URL lỗi (rỗng/thiếu giao thức/sai định dạng/ký tự lạ) và 1 luồng fallback (2 vòng duyệt). | `SonKhuat080706` | 6 | 8 | 12 | 8.33 | 1.00 | 1.00 | Thấp |
| 2.2.2 | [#14](https://github.com/DinhDat06/project-qldacnttt/issues/14) | Danh mục NFR: 4 nhóm chỉ số đo được (Accuracy, F1, FPR, thời gian phản hồi), timeout và 4 nguyên tắc an toàn/quyền riêng tư (1 vòng duyệt với QA). | `SonKhuat080706` | 6 | 8 | 12 | 8.33 | 1.00 | 1.00 | Thấp |
| 2.3.1 | [#15](https://github.com/DinhDat06/project-qldacnttt/issues/15) | 1 sơ đồ kiến trúc Mermaid và bảng ranh giới 6 thành phần (Web UI, FastAPI, validator, feature, passive fetch, model) trong tài liệu `05`, 2 vòng rà soát. | `SonKhuat080706` | 6 | 8 | 14 | 8.67 | 1.33 | 1.78 | Trung bình |
| 2.3.2 | [#16](https://github.com/DinhDat06/project-qldacnttt/issues/16) | Hợp đồng 1 endpoint `POST /api/v1/predictions` (8 trường response, 6 tình huống lỗi/fallback) và 1 sơ đồ sequence; M là đánh giá sơ bộ, không đổi 4 ngày lịch thành giờ. | `glitchez1761` | 6 | 8 | 12 | 8.33 | 1.00 | 1.00 | Thấp |
| 3.1.1 | [#17](https://github.com/DinhDat06/project-qldacnttt/issues/17) | Chọn 1 bộ dữ liệu URL có nhãn Phishing/Legitimate; kiểm tra nguồn, điều khoản/chi phí và ghi 1 bảng xuất xứ. BoE M=8h: rà nguồn 3h + xác minh nhãn/điều khoản 2h + lập hồ sơ nguồn 3h (M theo Issue). | `SonKhuat080706` | 6 | 8 | 14 | 8.67 | 1.33 | 1.78 | Trung bình |
| 3.1.2 | [#18](https://github.com/DinhDat06/project-qldacnttt/issues/18) | Làm sạch URL, xử lý thiếu/trùng và mất cân bằng; tạo 3 tập Train/Validation/Test độc lập, kiểm tra rò rỉ. BoE M=8h: rà/làm sạch 2h + cân bằng nhãn 2h + chia tập 2h + kiểm tra/ghi nhận 2h (M theo Issue). | `glitchez1761` | 6 | 8 | 16 | 9.00 | 1.67 | 2.78 | Trung bình |
| 3.2.1 | [#19](https://github.com/DinhDat06/project-qldacnttt/issues/19) | Xây 3 nhóm đặc trưng lexical/domain/host, tạo danh mục trường và kiểm tra cùng schema khi huấn luyện/dự đoán. BoE M=12h: lexical 4h + domain 4h + host 2h + kiểm tra nhất quán 2h (M theo Issue). | `minhhihi01` | 8 | 12 | 20 | 12.67 | 2.00 | 4.00 | **Cao** |
| 3.2.2 | [#20](https://github.com/DinhDat06/project-qldacnttt/issues/20) | Thu thập metadata công khai theo giới hạn, có timeout và fallback về đặc trưng URL; không đăng nhập, gửi form hoặc tải tệp. BoE M=12h: lấy metadata 4h + timeout/lỗi 3h + fallback 3h + kiểm tra 2h (M theo Issue). | `minhhihi01` | 8 | 12 | 24 | 13.33 | 2.67 | 7.11 | **Cao** |
| 3.3.1 | [#21](https://github.com/DinhDat06/project-qldacnttt/issues/21) | Tạo 1 pipeline baseline có cấu hình/seed, lưu mô hình và nạp lại để dự đoán tái lập. BoE M=12h: pipeline 3h + huấn luyện/cấu hình 4h + lưu/nạp lại 3h + kiểm tra tái lập 2h (M theo Issue). | `minhhihi01` | 8 | 12 | 20 | 12.67 | 2.00 | 4.00 | **Cao** |
| 3.3.2 | [#22](https://github.com/DinhDat06/project-qldacnttt/issues/22) | So sánh tối thiểu 2 mô hình trên cùng cách chia dữ liệu; lập bảng chỉ số và nêu căn cứ chọn mô hình. BoE M=12h: chuẩn bị cấu hình chung 2h + chạy/ghi kết quả 2 mô hình 4h + so sánh 3h + kết luận 3h (M theo Issue). | `minhhihi01` | 8 | 12 | 24 | 13.33 | 2.67 | 7.11 | **Cao** |
| 3.3.3 | [#23](https://github.com/DinhDat06/project-qldacnttt/issues/23) | Đánh giá mô hình đã chọn trên 1 tập độc lập, báo cáo Accuracy/Precision/Recall/F1/FPR và đóng gói. BoE M=8h: chuẩn bị tập 1h + tính 5 chỉ số 3h + đối chiếu ngưỡng 2h + đóng gói/báo cáo 2h (M theo Issue). | `glitchez1761` | 6 | 8 | 16 | 9.00 | 1.67 | 2.78 | Trung bình |
| 4.1.1 | [#24](https://github.com/DinhDat06/project-qldacnttt/issues/24) | Cài Python >=3.10 và bộ thư viện đã chọn trên 1 môi trường; tạo tệp phụ thuộc và xác nhận cài lại được. BoE M=6h: cài Python/thư viện 2h + cấu hình tệp 2h + thử cài lại/ghi lỗi 2h (M sơ bộ). | `glitchez1761` | 4 | 6 | 10 | 6.33 | 1.00 | 1.00 | Thấp |
| 4.1.2 | [#25](https://github.com/DinhDat06/project-qldacnttt/issues/25) | Thiết lập 1 cấu trúc thư mục trong `nhom6-66httt2/`, `.gitignore` và quy ước Git; kiểm tra các mục loại trừ chính. BoE M=4h: thống nhất/tạo cấu trúc 1.5h + `.gitignore` 1h + quy ước/kiểm tra 1.5h (M sơ bộ). | `glitchez1761` | 3 | 4 | 8 | 4.50 | 0.83 | 0.69 | Thấp |
| 4.2.1 | [#26](https://github.com/DinhDat06/project-qldacnttt/issues/26) | Kiểm tra 4 dạng đầu vào: rỗng, thiếu scheme, sai cú pháp/ký tự; gọi trích xuất đặc trưng, xử lý lỗi truy cập và fallback URL. BoE M=10h: kiểm tra đầu vào 2h + nối extractor 3h + lỗi/fallback 3h + kiểm thử 2h (M sơ bộ). | `DinhDat06` | 6 | 10 | 16 | 10.33 | 1.67 | 2.78 | Trung bình |
| 4.2.2 | [#27](https://github.com/DinhDat06/project-qldacnttt/issues/27) | Tích hợp 1 mô hình đã lưu qua API FastAPI hoặc giao diện gọi; trả kết quả dự đoán và lỗi đầu vào rõ ràng. BoE M=12h: nạp mô hình 3h + endpoint/gọi mô hình 4h + response/lỗi 3h + kiểm tra 2h (M theo Issue). | `minhhihi01` | 8 | 12 | 20 | 12.67 | 2.00 | 4.00 | **Cao** |
| 4.3.1 | [#28](https://github.com/DinhDat06/project-qldacnttt/issues/28) | Demo 1 màn hình nhập URL, gọi 1 endpoint dự đoán, hiển thị 3 trạng thái kết quả và thông báo lỗi; thay bằng API/CLI nếu Web UI trễ. M=12 giờ theo Issue; P=20 do công nghệ UI chưa chốt. | `SonKhuat080706` | 8 | 12 | 20 | 12.67 | 2.00 | 4.00 | **Cao** |
| 4.3.2 | [#29](https://github.com/DinhDat06/project-qldacnttt/issues/29) | Tích hợp 1 luồng URL → xử lý → dự đoán → hiển thị; kiểm tra kết quả và nhánh lỗi định dạng/truy cập. BoE M=8h: nối các bước 2h + xử lý lỗi 2h + chạy thử luồng 2h + ghi bằng chứng 2h (M theo Issue). | `glitchez1761` | 6 | 8 | 16 | 9.00 | 1.67 | 2.78 | Trung bình |
| 5.1.1 | [#30](https://github.com/DinhDat06/project-qldacnttt/issues/30) | Lập kế hoạch và ma trận kiểm thử cho 9 AC. BoE M=8h: rà 9 AC 2h + lập ma trận truy vết 2h + xác định nhóm test/điều kiện 2h + rà soát với nhóm 2h (M theo Issue). | `DinhDat06` | 6 | 8 | 12 | 8.33 | 1.00 | 1.00 | Thấp |
| 5.1.2 | [#31](https://github.com/DinhDat06/project-qldacnttt/issues/31) | Thiết kế ca cho 2 nhãn Phishing/Legitimate, 4 dạng URL lỗi và 1 tình huống website không truy cập. BoE M=8h: xác định dữ liệu đầu vào/kỳ vọng 2h + viết ca và dữ liệu thử 4h + rà soát bao phủ 2h (M theo Issue). | `SonKhuat080706`, `glitchez1761` | 6 | 8 | 12 | 8.33 | 1.00 | 1.00 | Thấp |
| 5.2.1 | [#32](https://github.com/DinhDat06/project-qldacnttt/issues/32) | Thực thi bộ ca theo ma trận AC01–AC09, lưu kết quả và lỗi. BoE M=12h: chuẩn bị môi trường/dữ liệu 2h + chạy ca và ghi kết quả 5h + kiểm tra lại ca lỗi 3h + lưu bằng chứng/tóm tắt 2h (M theo Issue). | `DinhDat06`, `SonKhuat080706` | 8 | 12 | 18 | 12.33 | 1.67 | 2.78 | Trung bình |
| 5.2.2 | [#33](https://github.com/DinhDat06/project-qldacnttt/issues/33) | Đo latency của luồng dự đoán và tổng hợp 5 chỉ số Accuracy/Precision/Recall/F1/FPR theo phạm vi test đã thống nhất. BoE M=8h: chuẩn bị phép đo 2h + chạy/ghi số liệu 3h + tính/đối chiếu chỉ số 2h + tổng hợp 1h (M theo Issue). | `DinhDat06` | 6 | 8 | 16 | 9.00 | 1.67 | 2.78 | Trung bình |
| 5.3.1 | [#34](https://github.com/DinhDat06/project-qldacnttt/issues/34) | Ghi nhận, ưu tiên lỗi theo ảnh hưởng AC, sửa lỗi trong phạm vi estimate và chạy lại ca bị ảnh hưởng. BoE M=12h: phân loại/ưu tiên 2h + sửa lỗi ưu tiên 5h + chạy lại ca liên quan 3h + hồi quy/lưu bằng chứng 2h (M theo Issue; số lỗi thực tế chưa xác nhận). | `glitchez1761`, `minhhihi01` | 8 | 12 | 20 | 12.67 | 2.00 | 4.00 | **Cao** |
| 5.3.2 | [#35](https://github.com/DinhDat06/project-qldacnttt/issues/35) | Tổng hợp báo cáo kiểm thử với truy vết 9 AC, số liệu chỉ số và bằng chứng thực thi. BoE M=8h: tổng hợp kết quả 2h + lập bảng bao phủ/kết luận 2h + sắp xếp liên kết bằng chứng 2h + rà soát/phát hành 2h (M theo Issue). | `glitchez1761` | 6 | 8 | 14 | 8.67 | 1.33 | 1.78 | Trung bình |
| 6.1.1 | [#39](https://github.com/DinhDat06/project-qldacnttt/issues/39) | Tổng hợp báo cáo tổng kết / README (15–20 trang, đối chiếu số liệu D06, 2 vòng rà soát). | `DinhDat06` | 4 | 6 | 10 | 6.33 | 1.00 | 1.00 | Thấp |
| 6.1.2 | [#36](https://github.com/DinhDat06/project-qldacnttt/issues/36) | Tài liệu cài đặt & sử dụng D07 (Python ≥ 3.10, FastAPI, Web UI) + 1 lượt chạy thử độc lập. | `SonKhuat080706`, `minhhihi01` | 6 | 8 | 14 | 8.67 | 1.33 | 1.77 | Trung bình |
| 6.2.1 | [#37](https://github.com/DinhDat06/project-qldacnttt/issues/37) | Bộ slide 12–15 trang và kịch bản demo end-to-end 3–5 phút (kèm phương án dự phòng). | `SonKhuat080706`, `minhhihi01` | 6 | 8 | 14 | 8.67 | 1.33 | 1.77 | Trung bình |
| 6.2.2 | [#38](https://github.com/DinhDat06/project-qldacnttt/issues/38) | Rà 7/7 tiêu chí checklist `README.md`, kiểm tra D01–D07 và mở Pull Request nộp GVHD. | `DinhDat06`, `glitchez1761` | 6 | 8 | 12 | 8.33 | 1.00 | 1.00 | Thấp |

## 4. Tổng hợp Bottom-Up

Sigma cấp 2 được gộp theo căn bậc hai tổng bình phương (`sqrt(sum(sigma_i^2))`), giả định bất định các gói độc lập. Nếu giả định này không phù hợp, cần rà soát tương quan; tổng sigma tuyến tính là cách nhìn bảo thủ hơn.

Tổng E được tính từ O/M/P chưa làm tròn của từng gói rồi mới hiển thị đến hai chữ số; vì vậy cộng các E đã hiển thị có thể lệch 0.01 giờ.

| WBS cấp 2 | Số gói | Tổng O | Tổng M | Tổng P | Tổng E (giờ) | ΣV (giờ²) | σ gộp = √ΣV (giờ) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.1 Khởi tạo dự án và tổ chức nhóm | 3 | 7 | 11 | 18 | 11.50 | 1.19 | 1.09 |
| 1.2 Hoạch định và kiểm soát phạm vi | 3 | 18 | 26 | 40 | 27.00 | 4.78 | 2.19 |
| 1.3 Quản lý tiến độ, rủi ro và điều phối | 3 | 18 | 26 | 42 | 27.33 | 6.00 | 2.45 |
| 2.1 Khảo sát và nghiên cứu AI | 2 | 14 | 20 | 32 | 21.00 | 4.56 | 2.13 |
| 2.2 Phân tích yêu cầu và ràng buộc | 2 | 12 | 16 | 24 | 16.67 | 2.00 | 1.41 |
| 2.3 Thiết kế kiến trúc nguyên mẫu | 2 | 12 | 16 | 26 | 17.00 | 2.78 | 1.67 |
| 3.1 Thu thập và chuẩn bị dữ liệu | 2 | 12 | 16 | 30 | 17.67 | 4.56 | 2.13 |
| 3.2 Phân tích và trích xuất đặc trưng | 2 | 16 | 24 | 44 | 26.00 | 11.11 | 3.33 |
| 3.3 Huấn luyện và đánh giá mô hình | 3 | 22 | 32 | 60 | 35.00 | 13.89 | 3.73 |
| 4.1 Môi trường và cấu trúc mã nguồn | 2 | 7 | 10 | 18 | 10.83 | 1.69 | 1.30 |
| 4.2 Thành phần xử lý và dự đoán | 2 | 14 | 22 | 36 | 23.00 | 6.78 | 2.60 |
| 4.3 Giao diện và tích hợp demo | 2 | 14 | 20 | 36 | 21.67 | 6.78 | 2.60 |
| 5.1 Kế hoạch và bộ kịch bản kiểm thử | 2 | 12 | 16 | 24 | 16.67 | 2.00 | 1.41 |
| 5.2 Thực thi kiểm thử hệ thống | 2 | 14 | 20 | 34 | 21.33 | 5.56 | 2.36 |
| 5.3 Xử lý lỗi và nghiệm thu | 2 | 14 | 20 | 34 | 21.33 | 5.78 | 2.40 |
| 6.1 Tài liệu và hướng dẫn | 2 | 10 | 14 | 24 | 15.00 | 2.78 | 1.67 |
| 6.2 Trình diễn và bàn giao | 2 | 12 | 16 | 26 | 17.00 | 2.78 | 1.67 |
| **Tổng trước dự phòng** | **38** | **228** | **325** | **548** | **346.00** | **85.00** | **9.22** |

### Khoảng tin cậy thống kê và đối chiếu Available Hours

Đầu vào: `E tổng = 346.00 giờ`; `V tổng = 85.00 giờ²` (cộng V chưa làm tròn của 38 gói); `σ tổng = sqrt(85.00) = 9.22 giờ`; `Available Hours = 4 × 96 = 384 giờ` theo [mục 4 của file 01](./01_co_cau_va_nang_luc_nguon_luc.md).

| Mức tin cậy | Khoảng | Biên độ (giờ) | Cận dưới (giờ) | Cận trên (giờ) | Giờ còn lại so với 384 | Cận trên / 384 | Đối chiếu |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 68.26% | E ± 1σ | ±9.22 | 336.78 | 355.22 | 28.78 | 92.51% | Đạt (cận trên < 384) |
| 95.45% | E ± 2σ | ±18.44 | 327.56 | 364.44 | 19.56 | 94.91% | Đạt (cận trên < 384) |
| 99.73% | E ± 3σ | ±27.66 | 318.34 | 373.66 | 10.34 | 97.31% | Đạt (cận trên < 384) |

- **Effort 38 gói WBS nằm trong quỹ giờ ở cả ba mức.** Quỹ 384 giờ cao hơn E tổng `38.00 giờ`, tương đương `4.12σ`.
- **Khi cộng thêm 26 giờ đào tạo/Pair Work** (file 01, mục 3.2, chưa nằm trong E), cận trên là `381.22` / `390.44` / `399.66` giờ: chỉ mức 68.26% còn trong quỹ; mức 95.45% và 99.73% vượt lần lượt `6.44` và `15.66` giờ.
- **Nếu dùng hết dự phòng 15%**, tổng kế hoạch `397.90 giờ` vượt quỹ `13.90 giờ`; khi đó cần giãn Target Date hoặc điều chỉnh phạm vi qua Change Request.
- **Giới hạn:** các khoảng trên giả định tổng effort xấp xỉ phân phối chuẩn và các gói độc lập. O/M/P là đánh giá chuyên gia, 384 giờ là capacity giả định; nếu các gói trễ cùng nguyên nhân, độ bất định thực tế sẽ lớn hơn.

### Dự phòng

- Chọn **Contingency Reserve = 15%** tổng E, nằm trong khoảng 10%–20% của hướng dẫn; áp dụng cho bất định kỹ thuật, dữ liệu và tích hợp.
- σ tổng của 38 gói: `√85.00 = 9.22 giờ` (giả định bất định các gói độc lập).
- Tổng hợp dự phòng và kế hoạch:

| Hạng mục | Effort (giờ) | Cách tính |
| --- | ---: | --- |
| Tổng cơ sở trước dự phòng | 346.00 | `ΣE_i` |
| **Dự phòng 15%** | **51.90** | `346.00 × 15%` |
| **Tổng kế hoạch** | **397.90** | `346.00 + 51.90` |

- 51.90 giờ là dự phòng thời gian/effort, không phải một gói WBS hay chi phí tiền mặt; không phân bổ ngược thành Estimate của các Issue.

## 5. Gói rủi ro cao và biện pháp kiểm soát

Ngưỡng **Cao** là `sigma >= 2.00 giờ` hoặc `P - O >= 12 giờ`, theo quy ước tại Mục 2. Biện pháp dưới đây là kế hoạch giảm thiểu; không hàm ý rủi ro đã xảy ra hay công việc đã hoàn tất.

| WBS | Issue | P - O (giờ) | sigma (giờ) | Nguồn bất định chính | Biện pháp kiểm soát / giảm thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| 1.3.3 | [#10](https://github.com/DinhDat06/project-qldacnttt/issues/10) | 12 | 2.00 | Lịch họp, biên bản và số vòng điều phối có thể thay đổi trong 8 tuần. | Lập lịch họp định kỳ, dùng mẫu biên bản/Change Log thống nhất; rà tải hàng tuần và ghi nhận phần phát sinh để xem xét qua CR. |
| 3.2.1 | [#19](https://github.com/DinhDat06/project-qldacnttt/issues/19) | 12 | 2.00 | Độ phức tạp và tính sẵn có của ba nhóm đặc trưng lexical/domain/host. | Chốt schema và danh sách trường trước khi triển khai; làm thử từng nhóm đặc trưng, kiểm tra cùng schema ở huấn luyện/dự đoán và loại trường không khả thi sớm. |
| 3.2.2 | [#20](https://github.com/DinhDat06/project-qldacnttt/issues/20) | 16 | 2.67 | Metadata có thể thiếu/không truy cập được; phụ thuộc timeout và giới hạn nguồn. | Giới hạn truy vấn, đặt timeout và xử lý lỗi; ưu tiên fallback về đặc trưng URL, ghi rõ trường thiếu và không để lỗi nguồn chặn pipeline. |
| 3.3.1 | [#21](https://github.com/DinhDat06/project-qldacnttt/issues/21) | 12 | 2.00 | Môi trường thư viện, cấu hình mô hình và khả năng tái lập kết quả. | Khóa phiên bản phụ thuộc/seed, lưu cấu hình và kiểm thử nạp lại mô hình bằng một smoke test độc lập. |
| 3.3.2 | [#22](https://github.com/DinhDat06/project-qldacnttt/issues/22) | 16 | 2.67 | Thời gian chạy và độ công bằng khi so sánh các mô hình ứng viên. | Giới hạn tối thiểu hai mô hình theo scope, dùng cùng một cách chia dữ liệu/chỉ số; ghi thời gian chạy và chọn phương án đơn giản hơn nếu tài nguyên vượt hạn. |
| 4.2.2 | [#27](https://github.com/DinhDat06/project-qldacnttt/issues/27) | 12 | 2.00 | Lỗi nạp mô hình, khác biệt hợp đồng API và xử lý đầu vào. | Chốt schema request/response trước tích hợp; kiểm thử smoke cho đầu vào hợp lệ và lỗi; giữ phương án gọi mô hình cục bộ nếu endpoint trễ. |
| 4.3.1 | [#28](https://github.com/DinhDat06/project-qldacnttt/issues/28) | 12 | 2.00 | Công nghệ giao diện chưa chốt và phụ thuộc endpoint. | Giới hạn phạm vi ở một màn hình/luồng demo, dùng mock API khi phát triển; nếu UI trễ, chuyển sang API/CLI theo phương án dự phòng đã nêu trong BoE. |
| 5.3.1 | [#34](https://github.com/DinhDat06/project-qldacnttt/issues/34) | 12 | 2.00 | Số lượng/mức độ lỗi chỉ rõ sau khi thực thi kiểm thử, có thể kéo theo nhiều vòng sửa lại. | Ưu tiên lỗi chặn AC và lỗi nghiêm trọng; chạy lại ca liên quan sau mỗi sửa đổi, lưu bằng chứng. Nếu khối lượng vượt estimate, ghi nhận và trình nhóm xem xét CR thay vì âm thầm mở rộng. |

## 6. Nguồn lực phi nhân sự và dự toán ngân sách sơ bộ

Ràng buộc tại Tuyên bố phạm vi là ngân sách tiền mặt 0 VNĐ, ưu tiên công cụ mã nguồn mở và tài nguyên miễn phí. Năng lực máy cá nhân/GPU, hạn mức cloud và nguồn dataset cụ thể chưa được xác minh; do đó các dòng ghi “cần xác nhận” là điều kiện trước khi chốt tính khả thi, không phải khẳng định nguồn lực đã sẵn sàng.

| Nhóm | Nguồn lực / lượng dự kiến | Dự toán tiền mặt | Căn cứ và giới hạn | Phương án thay thế / việc cần xác nhận |
| --- | --- | ---: | --- | --- |
| Compute | 4 máy tính cá nhân (1 máy/thành viên); chạy thử pipeline CPU trước | 0 VNĐ chi phí tăng thêm | RBS ghi nhận 4 máy cho 4 thành viên; CPU/RAM/GPU thực tế chưa có số liệu xác minh. | Kiểm tra cấu hình trước huấn luyện; giảm kích thước thử nghiệm hoặc dùng notebook miễn phí nếu đủ hạn mức. |
| Compute | Google Colab/Kaggle miễn phí, chỉ dùng khi máy cá nhân không đủ | 0 VNĐ theo baseline | Tài nguyên miễn phí có giới hạn thời gian, GPU/VRAM và phiên; chưa xác nhận tài khoản/hạn mức. | Dùng mô hình Scikit-learn trên CPU; không thuê GPU/VPS nếu chưa có phê duyệt ngân sách. |
| Dataset | Tối thiểu 10.000 URL có nhãn theo tiêu chí D2 trong scope | 0 VNĐ dự kiến | Chỉ chọn nguồn công khai có thể truy xuất và điều khoản/giấy phép phù hợp; chưa chốt dataset cụ thể. | Chuẩn bị nguồn công khai thay thế; dừng thu thập nguồn nếu giấy phép/điều khoản không rõ. |
| Phần mềm | Python >=3.10, Scikit-learn, FastAPI, GitHub và công cụ soạn thảo | 0 VNĐ dự kiến | Chọn bản miễn phí/mã nguồn mở; Node.js chỉ cần nếu nhóm chốt Web UI. | Dùng API/CLI theo phương án trong WBS nếu không triển khai Web UI. |
| Hosting/API trả phí | Không đưa vào baseline | 0 VNĐ | Scope yêu cầu demo cục bộ/server học thuật; chưa có yêu cầu hoặc báo giá dịch vụ trả phí. | Không phát sinh dịch vụ trả phí nếu chưa được nhóm/PM phê duyệt. |
| **Tổng ngân sách tiền mặt baseline** | | **0 VNĐ** | Phù hợp ràng buộc ngân sách trong scope; chưa bao gồm giá trị giờ công. | Mọi khoản chi thực tế cần CR/phê duyệt và cập nhật dự toán. |
| **Dự phòng rủi ro tiền mặt** | `15% × 0 VNĐ` | **0 VNĐ** | Tách riêng với dự phòng effort; không tự tạo nguồn tiền khi baseline bằng 0. | Nếu phát sinh chi phí, trình Change Request thay vì coi dự phòng tiền mặt đã được cấp. |

### Dự toán nhân công quy đổi giả định (VNĐ)

Để phục vụ thực hành lập dự toán CNTT theo chuẩn học phần, nhóm quy đổi giờ công sang VNĐ dựa trên mức lương Gross **Fresher IT tại Việt Nam (`50.000 – 80.000 VNĐ/giờ` theo báo cáo ITviec/TopDev)**, chọn đơn giá trung bình **`60.000 VNĐ/giờ`**:

| Hạng mục | Số giờ công | Đơn giá giả định | Thành tiền quy đổi (VNĐ) | Ghi chú |
|---|---:|---:|---:|---|
| Chi phí nhân công cơ sở (Baseline `E`) | 346.00 | 60.000 VNĐ/h | **20.760.000 VNĐ** | Giá trị quy đổi giả định (không phải tiền mặt chi trả) |
| Quỹ dự phòng rủi ro (`15%`) | 51.90 | 60.000 VNĐ/h | **3.114.000 VNĐ** | Tách riêng theo Contingency Reserve 15% |
| **Tổng dự toán nhân công quy đổi** | **397.90** | — | **23.874.000 VNĐ** | Phục vụ đối chiếu quy mô dự toán CNTT |

- **Chi phí tiền mặt thực chi (Out-of-Pocket):** Vẫn giữ nguyên **`0 VNĐ`** theo ràng buộc ngân sách.
- **Kịch bản Fallback:** Khi demo hoặc gặp giới hạn Free Tier (Google Colab / mạng), hệ thống chạy **cục bộ hoàn toàn trên CPU** với mô hình Scikit-learn đóng gói sẵn và FastAPI local.

## 7. Việc cần xác nhận trước khi đồng bộ GitHub Project

1. Nhóm xác nhận O/M/P sơ bộ và xử lý sai khác tên/deliverable giữa WBS 6.1.1 và Issue #39.
2. Xác nhận các M sơ bộ cho Issue chưa có Estimate bằng giờ; xác minh nhóm đồng phụ trách và người chịu trách nhiệm thực hiện.
3. Chỉ sau khi duyệt baseline mới cập nhật Estimate/Start Date/Target Date vào Project. Tài liệu này không thay đổi Issue, assignee, ngày, milestone hay custom fields.
4. Khi có dữ liệu máy tính, hạn mức compute và giấy phép dataset thật, cập nhật dự toán phi nhân sự; hiện chưa đủ bằng chứng để kết luận đã khả thi.
