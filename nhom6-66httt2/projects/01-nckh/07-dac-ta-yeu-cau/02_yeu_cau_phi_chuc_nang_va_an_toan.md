# 02. Yêu cầu phi chức năng, ngưỡng đánh giá và ràng buộc an toàn, quyền riêng tư (WBS 2.2.2, Issue #14)

> **Người phụ trách:** `SonKhuat080706` (BA). **Trạng thái:** bản nháp ngày 21/12/2026, chờ nhóm rà soát.
> **Căn cứ:** `01-pham-vi-du-an/02_tuyen_bo_pham_vi.md` (mục 4, 5.2, 6.2), `04_raci_va_kiem_soat_pham_vi.md` (phần 3.1, điểm lệch số 1), `05_thiet_ke_kien_truc_va_luong_du_lieu.md`, tài liệu khảo sát `05-khao-sat-nghien-cuu-ai/01_khao_sat_bai_toan_phishing.md` và đặc tả chức năng `01_dac_ta_yeu_cau_chuc_nang.md`.
> **Quy ước:** giá trị ghi "đề xuất" là do BA đề xuất để nhóm chốt. Chưa có số đo mô hình nào; mọi ngưỡng ở đây là **mức yêu cầu**, không phải kết quả đã đạt.

## 1. Thống nhất ngưỡng nghiệm thu giữa các hồ sơ

### 1.1. Hiện trạng: ba bộ ngưỡng khác nhau

Qua rà soát toàn bộ `01-pham-vi-du-an/` ngày 21/12/2026, các chỉ tiêu mô hình và thời gian phản hồi đang không đồng nhất. Điểm này cũng đã được QA/PMO ghi nhận là điểm lệch số 1 trong phần 3.1 của `04_raci_va_kiem_soat_pham_vi.md`.

| Hồ sơ | Accuracy | F1 | FPR | Thời gian phản hồi | Số mẫu |
|---|---|---|---|---|---|
| `01_tong_quan_va_muc_tieu.md` (SMART) | ≥ 95% | ≥ 0.94 | không nêu | < 2 giây (URL), < 5 giây (có trang) | không nêu |
| `02_tuyen_bo_pham_vi.md` (nghiệm thu) | ≥ 92% | ≥ 90% | ≤ 5% | ≤ 3 giây (đặc trưng cơ bản), ≤ 5 giây (có thu thập trang) | ≥ 10.000 |
| `03_wbs_phan_ra_cong_viec.md` (dự thảo cũ) | không nêu | ≥ 0,80 | không nêu | ≤ 5 giây | không nêu |

### 1.2. Đề xuất thống nhất (theo khuyến nghị đã nêu ở RACI phần 3.1, điểm 1)

| Chỉ tiêu | **Ngưỡng nghiệm thu bắt buộc** | Mục tiêu phấn đấu (stretch) | Nguồn của ngưỡng bắt buộc |
|---|---|---|---|
| Accuracy trên tập kiểm thử độc lập | ≥ 92% | ≥ 95% | `02_`, mục 4 |
| F1-score của lớp Phishing | ≥ 90% | ≥ 0.94 | `02_`, mục 4 |
| False Positive Rate (FPR) | ≤ 5% | không đặt | `02_`, mục 4 |
| Thời gian phản hồi trung bình, chế độ `url_only` | ≤ 3 giây | < 2 giây | `02_`, mục 4 |
| Thời gian phản hồi trung bình, chế độ `url_and_page` | ≤ 5 giây | không đặt | `02_`, mục 4 |
| Số mẫu huấn luyện và kiểm thử | ≥ 10.000 | PhiUSIIL: 235.795 (đã kiểm tra) | `02_`, mục 4 |

Lý do chọn: `02_` là tuyên bố phạm vi và là nơi định nghĩa tiêu chí nghiệm thu chính thức; mức của `01_` cao hơn nên giữ làm mục tiêu phấn đấu; ngưỡng `F1 ≥ 0,80` ở `03_` là dự thảo cũ, thấp hơn cả hai nên bỏ.

### 1.3. Việc cần làm để các hồ sơ khớp nhau

Các sửa này thuộc tệp của người khác; BA chỉ đề xuất, người phụ trách tự sửa theo quy trình của nhóm.

| Tệp | Việc cần sửa | Người xử lý (theo RACI) |
|---|---|---|
| `01_tong_quan_va_muc_tieu.md` (mục Measurable và mục tiêu thành công) | Ghi `Accuracy ≥ 95%`, `F1 ≥ 0.94`, `< 2 giây` là **mục tiêu phấn đấu**; thêm câu dẫn tới ngưỡng bắt buộc ở `02_` | PM (Đạt) |
| `03_wbs_phan_ra_cong_viec.md` (các dòng ghi `F1 >= 0,80`, `<= 5s`: gói 2.2.2, 3.3.3, 5.2.2 và danh sách việc cần chốt) | Thay bằng ngưỡng bắt buộc ở mục 1.2. Cùng lúc xử lý điểm lệch số 2 của RACI (mã `D01`–`D07`, `AC01`–`AC09` cũ chuyển sang `D1`–`D6`) | Dev/AI (Minh) |
| `02_tuyen_bo_pham_vi.md` | Đã bỏ cụm `Extension demo` (điểm lệch số 3 của RACI) trong commit kèm tài liệu này | BA (Sơn), đã làm |

## 2. Giao thức đo (để chỉ tiêu "đo được")

| Nội dung | Quy định đề xuất |
|---|---|
| Lớp dương | `Phishing`. Precision, Recall, F1 và FPR đều tính theo lớp này; FPR = FP / (FP + TN), tức tỉ lệ trang hợp pháp bị báo nhầm là Phishing |
| Dữ liệu | PhiUSIIL, sau khi khử 425 URL trùng; chia train/valid/test theo tỉ lệ cố định với `random_state` cố định, ưu tiên chia theo tên miền để tránh rò rỉ |
| Tập kiểm thử độc lập | Không dùng để chọn mô hình hay ngưỡng; chỉ chạy một lần khi báo cáo cuối; lưu mã băm tệp dữ liệu và phiên bản mô hình cùng kết quả |
| Báo cáo | Accuracy, Precision, Recall, F1, FPR, ma trận nhầm lẫn; đồng thời báo cáo Recall tại FPR thấp hơn (ví dụ 1%) như thông tin bổ sung, **không** là tiêu chí nghiệm thu |
| Thời gian phản hồi | Đo từ lúc API nhận request đến lúc trả response, trên máy đại diện, tối thiểu 100 lượt cho mỗi chế độ; báo cáo trung bình và phân vị 95; ghi cấu hình máy |
| Tỉ lệ nhãn | PhiUSIIL gồm 134.850 nhãn `1` và 100.945 nhãn `0` (khoảng 57% và 43%); khi báo cáo phải nêu tỉ lệ này |

Lưu ý về ý nghĩa của ngưỡng: các bài tổng quan trong tài liệu khảo sát cho biết triển khai công nghiệp thường cần Recall ở FPR rất thấp (khoảng 0,1%), trong khi ngưỡng bắt buộc của nhóm là `FPR ≤ 5%`, tức cứ 20 trang hợp pháp có thể bị báo nhầm khoảng 1 trang. Mức này chấp nhận được cho nguyên mẫu học tập nhưng không đủ để dùng thật; phải ghi rõ trong báo cáo cuối (D6).

## 3. Danh mục yêu cầu phi chức năng

Mỗi yêu cầu có tiêu chí đo được và cách kiểm.

### 3.1. Hiệu năng và dữ liệu

| Mã | Yêu cầu | Tiêu chí đo được | Cách kiểm |
|---|---|---|---|
| NFR-P1 | Độ chính xác mô hình | Accuracy ≥ 92% trên tập kiểm thử độc lập | WBS 3.3.3, 5.2.2 |
| NFR-P2 | Cân bằng phát hiện | F1 của lớp Phishing ≥ 90% | WBS 3.3.3, 5.2.2 |
| NFR-P3 | Hạn chế báo nhầm | FPR ≤ 5% | WBS 3.3.3, 5.2.2 |
| NFR-P4 | Thời gian phản hồi chế độ `url_only` | Trung bình ≤ 3 giây | WBS 5.2.2 |
| NFR-P5 | Thời gian phản hồi chế độ `url_and_page` | Trung bình ≤ 5 giây | WBS 5.2.2 |
| NFR-P6 | Quy mô dữ liệu | ≥ 10.000 mẫu, tỉ lệ nhãn được nêu rõ | WBS 3.1.1, 3.1.2 |

### 3.2. Độ tin cậy, khả dụng và bảo trì

| Mã | Yêu cầu | Tiêu chí đo được | Cách kiểm |
|---|---|---|---|
| NFR-R1 | API không bị dừng khi gặp đầu vào hoặc lỗi bất thường | Mọi lớp lỗi ở FR-09 trả JSON có cấu trúc, không trả stack trace; không có request nào làm tiến trình dừng trong bộ kiểm thử | WBS 5.2.1 |
| NFR-U1 | Giao diện dễ dùng | Người dùng nhập một URL và nhận kết quả với ba trạng thái An toàn, Nghi ngờ, Nguy hiểm; chạy được trên Chrome, Edge và Firefox | WBS 5.2.1 |
| NFR-M1 | Cài đặt lặp lại được | Chạy được theo hướng dẫn trên Python ≥ 3.10; phiên bản thư viện ghim trong `requirements.txt`. `Node.js ≥ 18` chỉ cần nếu chọn React/Next.js; với giao diện HTML/CSS/JS thuần (đề xuất ở mục 5.4 file 01 TH3) thì không bắt buộc | WBS 4.1.1, 6.1.2 |
| NFR-M2 | Kiểm thử tự động tối thiểu | Có bộ kiểm thử `pytest` cho validator, hàm đặc trưng và hợp đồng API | WBS 5.1.1, 5.2.1 |

### 3.3. Timeout và giới hạn tài nguyên (đề xuất, nhóm chốt trước WBS 4.2.2)

Tài liệu 05 yêu cầu các giá trị cụ thể này phải được thống nhất trước khi triển khai.

| Giới hạn | Giá trị đề xuất | Lý do |
|---|---|---|
| Thời gian xử lý tối đa một request (toàn bộ) | 5 giây | Khớp ngưỡng `≤ 5 giây` của chế độ có đọc trang |
| Timeout đọc trang (kết nối và đọc) | 3 giây | Chừa thời gian cho tính đặc trưng và dự đoán trong 5 giây |
| Số lần chuyển hướng (redirect) tối đa | 3 | Tránh vòng lặp và né tránh bằng chuỗi chuyển hướng |
| Kích thước phản hồi trang tối đa | 1 MB | Giới hạn tải và rủi ro tài nguyên |
| Độ dài URL tối đa | 2.048 ký tự | Cùng giá trị với FR-02 |
| Kích thước body request tối đa | 4 KB | Chỉ nhận một URL mỗi lượt |
| Giới hạn tần suất | 30 request mỗi phút mỗi địa chỉ | Giảm lạm dụng khi demo; trả `429 rate_limited` |

## 4. Ràng buộc an toàn

Mọi truy cập mạng từ máy chủ tới URL do người dùng cung cấp được xem là truy cập tới một đích không tin cậy. Mặc định hệ thống chỉ phân tích chuỗi URL (không gọi mạng); chỉ bật đọc trang khi các biện pháp dưới đây đã được áp dụng (khớp tài liệu 05).

| Mã | Quy tắc | Căn cứ |
|---|---|---|
| NFR-S1 | **Không gửi form, không đăng nhập, không bấm hay tương tác** với website đích; không chạy JavaScript và không tải tệp từ trang | Issue #14; `02_` mục 6.2 (chỉ đọc thụ động) |
| NFR-S2 | Đọc trang ở chế độ thụ động, tôn trọng `robots.txt` và giới hạn tần suất; không vượt CAPTCHA hoặc kiểm soát truy cập | `02_` mục 6.2 |
| NFR-S3 | Chống truy cập địa chỉ nội bộ (SSRF): chỉ `http`/`https`, xác minh TLS; chặn loopback, private, link-local, multicast, reserved; kiểm tra địa chỉ sau khi phân giải DNS và ở **mỗi** lần chuyển hướng | Tài liệu 05 |
| NFR-S4 | Coi URL và nội dung trang là dữ liệu không tin cậy: giao diện hiển thị URL và kết quả bằng văn bản thuần (không chèn HTML), để tránh XSS | Thiết kế an toàn cho D5 |
| NFR-S5 | Không coi URL là an toàn chỉ vì request hợp lệ; kết quả chỉ hỗ trợ tham khảo, không bảo đảm website an toàn | Tài liệu 05 |
| NFR-S6 | Nếu không áp dụng được các biện pháp NFR-S1 đến NFR-S3 thì **tắt đọc trang** và chỉ trả kết quả `url_only` | Tài liệu 05 |
| NFR-S7 | Giới hạn kích thước request và tần suất (mục 3.3) | Tài liệu 05 |

## 5. Quyền riêng tư và pháp lý

| Mã | Quy tắc | Căn cứ |
|---|---|---|
| NFR-D1 | Không thu thập dữ liệu cá nhân nhạy cảm của người dùng cuối; không có tài khoản và không lưu lịch sử kiểm tra | `02_` mục 5.2 |
| NFR-D2 | URL người dùng nhập có thể chứa mã định danh hoặc thông tin cá nhân (ví dụ trong chuỗi truy vấn): **không lưu URL** sau khi trả kết quả; log vận hành chỉ ghi `request_id`, thời điểm, mã kết quả và độ dài URL; không ghi chuỗi truy vấn, credential hay nội dung trang | Tài liệu 05 (mục lưu vết) |
| NFR-D3 | Từ chối URL có credential nhúng (`user:pass@`) và không bao giờ ghi lại phần credential | FR-02 |
| NFR-D4 | Dữ liệu huấn luyện: ghi rõ nguồn, ngày tải và giấy phép (PhiUSIIL: CC BY 4.0, phải ghi công tác giả); không đưa tệp dữ liệu hay mô hình lớn lên repository | `01_co_cau_va_nang_luc_nguon_luc.md` mục 5.3 và 7.5 |
| NFR-D5 | Cách diễn đạt kết quả trên giao diện dùng ngôn ngữ thận trọng, ví dụ "có dấu hiệu lừa đảo", tránh khẳng định một tên miền cụ thể là lừa đảo vì mô hình có thể sai | Tránh gây hiểu nhầm cho người dùng |
| NFR-D6 | Chi phí 0 VNĐ; không dùng API trả phí; chỉ dùng thư viện mã nguồn mở và hạ tầng miễn phí hoặc máy cá nhân | `02_` mục 6.2 |

## 6. Ma trận truy vết

| Yêu cầu | Liên quan tới yêu cầu chức năng | Sản phẩm | Cách kiểm |
|---|---|---|---|
| NFR-P1 đến NFR-P3 | FR-05, FR-06 | D3 | WBS 3.3.3, 5.2.2 |
| NFR-P4, NFR-P5 | FR-04, FR-08 | D4 | WBS 5.2.2 |
| NFR-R1, NFR-U1 | FR-09, FR-10 | D4, D5 | WBS 5.2.1 |
| NFR-S1 đến NFR-S7 | FR-02, FR-08 | D4 | WBS 5.2.1 |
| NFR-D1 đến NFR-D6 | FR-02, FR-11, FR-12 | D2, D4, D5 | WBS 5.2.1, 6.1.2 |

## 7. Đối chiếu tiêu chí nghiệm thu của Issue #14

| Tiêu chí | Đáp ứng ở | Trạng thái |
|---|---|---|
| Chỉ số nghiệm thu đo được và thống nhất giữa các hồ sơ | Mục 1 (bảng thống nhất và việc sửa các hồ sơ), mục 2 (giao thức đo), mục 3.1 | **Một phần**: tài liệu này đã đề xuất bộ ngưỡng thống nhất; các tệp `01_` và `03_` vẫn phải được Đạt và Minh sửa thì các hồ sơ mới khớp nhau |
| Nêu timeout, không gửi form/đăng nhập và biện pháp bảo vệ dữ liệu cá nhân | Mục 3.3 (timeout), mục 4 (NFR-S1 đến S7), mục 5 (NFR-D1 đến D6) | Đã có bản nháp |

## 8. Điểm còn mở

| Điểm | Ai chốt | Khi nào |
|---|---|---|
| Nhóm xác nhận bộ ngưỡng ở mục 1.2 và đồng ý sửa `01_`, `03_` theo mục 1.3 | PM, Dev/AI, BA | Trước khi khóa Baseline |
| Các giá trị timeout và giới hạn ở mục 3.3 | Nhóm | Trước WBS 4.2.2 |
| Có bật đọc trang trong V1.0 (ảnh hưởng NFR-P5 và toàn bộ mục 4) | Nhóm, sau khi đo mô hình chỉ dùng URL | WBS 3.3.1 |
| Các chỉ tiêu có đạt được hay không | Chỉ biết sau khi huấn luyện và đo | WBS 3.3.x, 5.2.2 |
