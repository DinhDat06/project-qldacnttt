# 01. Cơ Cấu Và Năng Lực Nguồn Lực

## 1. Thông tin và căn cứ

- **Dự án:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm:** `nhom6-66httt2` — lớp `QLDACNTT-66HTTT2`
- **Thời lượng lập kế hoạch:** 156 ngày (≈ 22,29 tuần; ngày 0 = 01/12/2026 → hạn 05/05/2027) theo CR-02 (đề xuất, chờ duyệt); trước đó kế hoạch dùng khung 8 tuần (56 ngày) theo hồ sơ tổng quan, hạn gốc của học phần là 14/02/2027.
- **Thành viên:** lấy theo `danhsachnhom.md`. Tên “Chu Minh” được chuẩn hóa thành **Chu Văn Minh** theo hồ sơ nhóm.
- **Căn cứ:** hồ sơ thành viên, tuyên bố phạm vi, WBS, RACI và tài liệu cấu hình GitHub Project của Task 01/02.

> **Trạng thái số liệu:** Vai trò và phạm vi dự án được lấy từ hồ sơ. Mức 16 giờ rảnh/tuần/người do nhóm thống nhất tạm thời (xem C09 trong file 04); phần diễn giải giờ theo tuần (mục 4.1) là **số liệu giả định phục vụ bài thực hành**, không phải thời khóa biểu thực tế; cấu hình máy (mục 5.1) của cả 4 thành viên đã được xác minh bằng ảnh chụp hệ thống. Bảng giờ dưới đây là **giả định lập kế hoạch đồng đều**, còn Skill Matrix là **đánh giá sơ bộ theo vai trò được giao**, không phải kết quả kiểm tra hoặc xác nhận năng lực cá nhân. Cần các thành viên rà soát trước khi dùng làm baseline chính thức.

> **Cập nhật theo CR-02 (đề xuất, chờ duyệt):** khung thời gian đổi từ 56 ngày (8 tuần) sang **156 ngày (≈ 22,29 tuần, từ 01/12/2026 đến hạn 05/05/2027)**. Quỹ giờ khả dụng tính lại: **267.43 giờ/người, 1069.71 giờ toàn nhóm** (trước đây 96 và 384 giờ). Phạm vi, 38 gói WBS, E/σ, phân công và cấu hình máy **không đổi**; mức Utilization giảm tương ứng.

## 2. RBS — Cấu trúc phân rã nguồn lực

| Mã RBS | Nhóm nguồn lực | Nguồn lực cần cho dự án | Đơn vị / cách theo dõi | Trạng thái và lưu ý |
|---|---|---|---|---|
| 1 | **Nhân lực** | 4 thành viên: PM (Nguyễn Đình Đạt), BA (Khuất Duy Sơn), Dev/AI (Chu Văn Minh), QA/PMO (Đỗ Mạnh Hùng). Cả nhóm phối hợp họp, rà soát và tích hợp; phân công chi tiết theo WBS/RACI. | Person-hours theo WBS và từng thành viên. | Danh tính, vai trò có trong hồ sơ; phân bổ giờ khả dụng bên dưới là giả định đều nhau. |
| 2 | **Hạ tầng tính toán & thiết bị** | Máy tính cá nhân để soạn tài liệu, lập trình, xử lý dữ liệu và chạy thử; GPU/CPU máy cá nhân nếu phù hợp; Colab miễn phí dự phòng cho notebook/huấn luyện; Kaggle có thể dùng làm nguồn dữ liệu công khai. | CPU/RAM/GPU và dung lượng máy; giờ GPU; dung lượng dữ liệu (GB); tài khoản/nền tảng. | Cấu hình 4 máy đã xác minh tại mục 5.1; chưa xác nhận quyền truy cập/tài nguyên Cloud. Có 3 GPU rời (Sơn: NVIDIA RTX 3050 6 GB; Hùng: NVIDIA RTX 3050 ~4 GB; Minh: AMD RX 6550M 4 GB), không dựa vào GPU rời cho baseline; không giả định có VPS, database hosting hay thiết bị thu thập riêng. |
| 3 | **Phần mềm, API & dữ liệu** | GitHub repository/Project #3; công cụ tài liệu và sơ đồ; Python và thư viện xử lý dữ liệu/ML; FastAPI; Web UI theo phạm vi; các nguồn URL Phishing/Legitimate công khai. | Tài khoản; phiên bản/phạm vi sử dụng; số mẫu và dung lượng dataset; API/token nếu phát sinh. | Hồ sơ nêu GitHub, Markdown, VS Code, Excel, Draw.io/Mermaid; Python ≥ 3.10, Scikit-learn/PyTorch, Pandas, BeautifulSoup, FastAPI và HTML/CSS/JS hoặc React/Next.js. Chưa xác nhận cài đặt thực tế, lựa chọn frontend/model cuối cùng hoặc API trả phí. |
| 4 | **Ngân sách & dự phòng** | Chi phí trực tiếp Cloud/API/hosting/tên miền/khảo sát/in ấn; giá trị quy đổi nhân công nếu nhóm và giảng viên thống nhất; dự phòng rủi ro. | VNĐ; cập nhật khi có khoản chi hoặc thay đổi phạm vi được duyệt. | Ràng buộc Task 01 là **chi phí tiền mặt 0 VNĐ**, dùng phần mềm mã nguồn mở và hạ tầng miễn phí. Dự phòng được lập 15% chi phí trực tiếp cơ sở; với cơ sở hiện tại bằng 0 VNĐ thì dự phòng tính ra 0 VNĐ, không phải nguồn tiền đã được cấp. Nhân công quy đổi theo đơn giá giả định 60.000 VNĐ/giờ tại mục 6 của file 02, chỉ để tham khảo, không phải tiền chi ra. |

### 2.1. Phân rã nhân lực theo vai trò

| Thành viên | Tài khoản GitHub ghi trong hồ sơ Task 02 | Vai trò chính | Năng lực/đóng góp dự kiến theo hồ sơ |
|---|---|---|---|
| Nguyễn Đình Đạt | `DinhDat06` | PM | Điều phối, kế hoạch, theo dõi mốc và tổng hợp hồ sơ. |
| Khuất Duy Sơn | `SonKhuat080706` | BA | Phân tích phạm vi/yêu cầu; hỗ trợ nghiên cứu và dữ liệu; phụ trách Web UI theo RACI. |
| Chu Văn Minh | `minhhihi01` | Dev/AI | Nghiên cứu và xây dựng pipeline dữ liệu, mô hình AI, API và tích hợp kỹ thuật. |
| Đỗ Mạnh Hùng | `glitchez1761` | QA/PMO | RACI, kiểm soát thay đổi, kế hoạch và thực thi kiểm thử, theo dõi rủi ro/chất lượng. |

Phân công theo vai trò không thay thế bảng effort theo từng gói WBS cấp 3. Bảng này mô tả nguồn lực và năng lực dự kiến; demand PERT phải được trình bày ở tài liệu `02_bang_uoc_luong_pert_wbs.md`.

### 2.2. Phân rã RBS chi tiết (cấp 2)

| Mã RBS | Nguồn lực cụ thể | Thuộc tính theo dõi | Gói WBS sử dụng chính | Người quản lý nguồn lực |
|---|---|---|---|---|
| 1.1 | PM — Nguyễn Đình Đạt | Vai trò, Skill 1–5, 16 giờ/tuần, FF 0.75 | 1.1.2, 1.1.3, 1.3.1, 1.3.3, 2.1.2, 4.2.1, 5.1.1, 5.2.1, 5.2.2, 6.1.1, 6.2.2 | PM |
| 1.2 | BA — Khuất Duy Sơn | Vai trò, Skill 1–5, 16 giờ/tuần, FF 0.75 | 1.1.1, 1.2.1, 2.1.1, 2.2.x, 2.3.1, 3.1.1, 4.3.1, 5.1.2, 5.2.1, 6.1.2, 6.2.1 | PM |
| 1.3 | Dev/AI — Chu Văn Minh | Vai trò, Skill 1–5, 16 giờ/tuần, FF 0.75 | 1.2.2, 3.2.x, 3.3.1, 3.3.2, 4.2.2, 5.3.1, 6.1.2, 6.2.1 | PM |
| 1.4 | QA/PMO — Đỗ Mạnh Hùng | Vai trò, Skill 1–5, 16 giờ/tuần, FF 0.75 | 1.2.3, 1.3.2, 2.3.2, 3.1.2, 3.3.3, 4.1.x, 4.3.2, 5.1.2, 5.3.x, 6.2.2 | PM |
| 2.1 | Máy tính cá nhân (4 máy) | CPU, RAM, GPU/VRAM, dung lượng trống, hệ điều hành | 3.1–3.3, 4.1–4.3, 5.2 | Từng thành viên; QA tổng hợp |
| 2.2 | Google Colab (bản miễn phí) | Giờ GPU/phiên, loại GPU được cấp | 3.3.1, 3.3.2 (chỉ khi CPU không đủ) | Dev/AI |
| 2.3 | Kaggle (Datasets/Notebooks miễn phí) | Dataset, giờ GPU/tuần nếu dùng | 3.1.1, 3.3.x | BA (dữ liệu), Dev/AI (compute) |
| 2.4 | Máy chủ demo cục bộ (localhost) | Cổng, thời gian phản hồi | 4.2.2, 4.3.x, 5.2.x, 6.2.1 | Dev/AI |
| 3.1 | GitHub repository + Project #3 | Nhánh, Issues, custom fields | Toàn bộ | PM |
| 3.2 | Python ≥ 3.10, Pandas, Scikit-learn, (PyTorch tùy chọn), BeautifulSoup, FastAPI | Phiên bản ghim trong `requirements.txt` | 3.x, 4.x | Dev/AI; QA kiểm tra tái tạo |
| 3.3 | Node.js ≥ 18.x / HTML-CSS-JS (nếu làm Web UI) | Phiên bản, `package.json` | 4.3.1 | BA |
| 3.4 | Dataset URL công khai (PhiUSIIL – UCI, PhishTank, OpenPhish, Tranco, Kaggle) | Nguồn, ngày tải, giấy phép, số mẫu, dung lượng | 3.1.x, 3.2.x | BA; QA kiểm tra giấy phép |
| 3.5 | VS Code, Markdown, Excel, Draw.io/Mermaid | Tài khoản/phiên bản | 1.x, 2.x, 6.x | Từng thành viên |
| 4.1 | Ngân sách tiền mặt | VNĐ (baseline 0 VNĐ) | Toàn bộ | PM |
| 4.2 | Contingency Reserve (effort) | 15% × ΣE = 51.90 giờ | Dùng cho rủi ro, đào tạo/Pair Work | PM |
| 4.3 | Dự phòng tiền mặt | 15% × chi phí trực tiếp = 0 VNĐ | Chỉ phát sinh khi có CR được duyệt | PM |

## 3. Skill Matrix sơ bộ

Thang điểm: **1** = chưa biết hoặc cần hướng dẫn nhiều; **2** = có kiến thức cơ bản, còn cần hỗ trợ khi làm; **3** = làm được công việc cơ bản độc lập; **4** = làm tốt phần việc phức tạp và có thể kèm người khác; **5** = chuyên gia, có thể hỗ trợ người khác. Mức 1, 3, 5 theo đề TH3; mức 2, 4 do nhóm diễn giải thêm. Các mức **chưa được thành viên tự chấm**, chỉ là giả định ban đầu dựa trên vai trò và phân công trong hồ sơ.

| Kỹ năng cốt lõi | Nguyễn Đình Đạt (PM) | Khuất Duy Sơn (BA) | Chu Văn Minh (Dev/AI) | Đỗ Mạnh Hùng (QA/PMO) |
|---|---:|---:|---:|---:|
| Quản lý dự án, lập kế hoạch và điều phối | 4 | 2 | 2 | 3 |
| Phân tích nghiệp vụ, yêu cầu và phạm vi | 3 | 4 | 2 | 3 |
| Python và Machine Learning | 2 | 2 | 4 | 2 |
| Thu thập, làm sạch và phân tích dữ liệu | 2 | 3 | 4 | 2 |
| Thiết kế hệ thống và Backend/API | 2 | 2 | 4 | 2 |
| Frontend/Web UI | 2 | 3 | 2 | 2 |
| Kiểm thử, QA và quản lý rủi ro | 3 | 2 | 2 | 4 |
| Viết tài liệu/báo cáo khoa học | 3 | 3 | 2 | 3 |

### Nhận định kỹ năng cần kiểm chứng

- **Skill gap cần theo dõi:** năng lực triển khai frontend/API và đánh giá ML chưa có bằng chứng sản phẩm để xác nhận; người nhận việc nên ghép cặp với người phụ trách tương ứng, thực hiện review theo WBS và cập nhật điểm sau khi có bài thực hành.
- **Rủi ro SPOF tiềm tàng:** các việc ML/pipeline (Dev/AI), QA/PMO và quản lý phạm vi đang tập trung theo vai trò một người. Đây là rủi ro theo phân công, chưa khẳng định người còn lại không có kỹ năng. Cần chỉ định backup, ghi hướng dẫn chạy, chia sẻ notebook/môi trường và có review chéo trước các mốc quan trọng.
- **Xác nhận:** từng thành viên cần tự chấm lại ma trận, ghi minh chứng (môn học, bài tập, dự án hoặc sản phẩm đã làm) và thống nhất người backup trước khi khóa baseline nguồn lực.

### 3.1. Skill Matrix theo mẫu TH3 (5 nhóm kỹ năng)

Bảng dưới đây gom 8 kỹ năng ở trên về 5 nhóm kỹ năng theo mẫu của bài TH3, để đối chiếu trực tiếp với mức yêu cầu của từng gói WBS. Quy tắc gom: **Python/ML** = dòng “Python và Machine Learning”; **Xử lý dữ liệu** = dòng “Thu thập, làm sạch và phân tích dữ liệu”; **Hệ thống** = dòng “Thiết kế hệ thống và Backend/API”; **BA/Tài liệu** = điểm cao hơn giữa “Phân tích nghiệp vụ” và “Viết tài liệu/báo cáo khoa học”; **QA/Thử nghiệm** = dòng “Kiểm thử, QA và quản lý rủi ro”.

| Thành viên | Vai trò | Python/ML | Xử lý dữ liệu | Hệ thống | BA/Tài liệu | QA/Thử nghiệm | Thế mạnh / có thể hỗ trợ người khác |
|---|---|:-:|:-:|:-:|:-:|:-:|---|
| Nguyễn Đình Đạt | PM | 2 | 2 | 2 | 3 | 3 | Lập kế hoạch, điều phối (QLDA = 4) |
| Khuất Duy Sơn | BA | 2 | 3 | 2 | 4 | 2 | Phân tích yêu cầu, tài liệu; Web UI (3) |
| Chu Văn Minh | Dev/AI | 4 | 4 | 4 | 2 | 2 | Mentor ML, dữ liệu, Backend/API |
| Đỗ Mạnh Hùng | QA/PMO | 2 | 2 | 2 | 3 | 4 | Mentor kiểm thử, quản lý rủi ro |

### 3.2. Mức yêu cầu kỹ năng và Skill Gap theo phân công sau cân bằng

Mức yêu cầu được đặt theo thang 1–5: **3** cho gói cần làm độc lập mức cơ bản; **4** cho gói lõi kỹ thuật. Người phụ trách lấy theo phân công sau Resource Smoothing tại [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md). **Gap = mức yêu cầu − mức hiện tại** (chỉ ghi khi > 0).

| Mã gap | WBS / Issue | Kỹ năng yêu cầu | Mức yêu cầu | Người phụ trách | Mức hiện tại | Gap | Giờ đào tạo (người học) | Giờ mentor | Cặp Pair Work |
|---|---|---|:-:|---|:-:|:-:|:-:|:-:|---|
| G01 | 2.1.2 (#12) | Python/ML | 3 | Nguyễn Đình Đạt | 2 | 1 | 3 | 2 (workshop chung) | Đạt – Minh |
| G02 | 4.2.1 (#26) | Hệ thống/Backend | 3 | Nguyễn Đình Đạt | 2 | 1 | 3 | — (dùng chung buổi G01) | Đạt – Minh |
| G03 | 2.3.1 (#15) | Hệ thống | 3 | Khuất Duy Sơn | 2 | 1 | 3 | — (dùng chung buổi G01) | Sơn – Minh |
| G04 | 5.1.2 (#31), 5.2.1 (#32) | QA/Thử nghiệm | 3 | Khuất Duy Sơn | 2 | 1 | 3 | 1 | Sơn – Hùng |
| G05 | 2.3.2 (#16), 4.1.1 (#24), 4.3.2 (#29) | Hệ thống/tích hợp | 3 | Đỗ Mạnh Hùng | 2 | 1 | 4 | — (dùng chung buổi G01) | Hùng – Minh |
| G06 | 3.1.2 (#18) | Xử lý dữ liệu | 3 | Đỗ Mạnh Hùng | 2 | 1 | 3 | 1 | Hùng – Minh |
| G07 | 3.3.3 (#23) | Python/ML (đánh giá mô hình) | 3 | Đỗ Mạnh Hùng | 2 | 1 | 3 | (gộp với G06) | Hùng – Minh |
| G08 | 1.2.2 (#6), 6.1.2 (#36), 6.2.1 (#37) | BA/Tài liệu | 3 | Chu Văn Minh | 2 | 1 | 0 | 0 | Minh – Sơn (Sơn viết chính, Minh cung cấp nội dung kỹ thuật) |
| — | 3.2.x, 3.3.1–3.3.2, 4.2.2 | Python/ML, Hệ thống | 4 | Chu Văn Minh | 4 | 0 | 0 | 0 | Không có gap; xem SPOF ở mục 3.3 |
| — | 4.3.1 (#28) | Frontend/Web UI | 3 | Khuất Duy Sơn | 3 | 0 | 0 | 0 | Không có gap |

**Cách tổ chức đào tạo:** Minh tổ chức **1 buổi workshop chung 2 giờ** (Python/ML cơ bản, cấu trúc FastAPI, hợp đồng dữ liệu/API) cho Đạt, Sơn, Hùng — dùng chung cho G01, G02, G03, G05 — và **1 giờ review** pipeline làm sạch/đánh giá mô hình cho Hùng (G06, G07). Hùng dành **1 giờ** hướng dẫn Sơn viết và thực thi ca kiểm thử (G04). G08 không cần đào tạo riêng vì Sơn giữ vai trò viết chính ở các gói đồng phụ trách.

**Tổng giờ đào tạo / Pair Work dự kiến:**

| Thành viên | Giờ tự học/đào tạo | Giờ làm mentor | Tổng giờ phát sinh | E sau cân bằng (file 03) | E + đào tạo | Available Hours | Utilization nếu cộng đào tạo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nguyễn Đình Đạt | 6 | 0 | 6 | 82.33 | 88.33 | 267.43 | 33.03% (Dư tải) |
| Khuất Duy Sơn | 6 | 0 | 6 | 87.50 | 93.50 | 267.43 | 34.96% (Dư tải) |
| Chu Văn Minh | 0 | 3 | 3 | 92.00 | 95.00 | 267.43 | 35.52% (Dư tải) |
| Đỗ Mạnh Hùng | 10 | 1 | 11 | 84.16 | 95.16 | 267.43 | 35.58% (Dư tải) |
| **Tổng nhóm** | **22** | **4** | **26** | **345.99** | **371.99** | **1069.71** | **34.77%** |

Nhận xét: tổng **26 giờ** đào tạo/Pair Work được tạm lấy từ Contingency Reserve `51.90 giờ` (còn lại `25.90 giờ`). Khi khóa baseline, nhóm cần ghi 26 giờ này vào Basis of Estimates của các gói WBS tương ứng ở file 02 và cập nhật utilization ở file 03. Với khung 156 ngày (Available Hours `267.43 giờ/người`), sau khi cộng đào tạo **cả 4 thành viên đều ở mức Dư tải (33.03%–35.58%, < 60%)**, không ai vượt 100%, chênh lệch tải `2.55` điểm phần trăm; tổng nhóm dùng `34.77%` capacity. Capacity còn dư rất lớn nên mọi phát sinh có thể hấp thụ bằng giờ công sẵn có. **Nhận xét trung thực:** Utilization thấp vì quỹ giờ cả nhóm tăng mạnh còn tổng effort (E) giữ nguyên; thời gian dự án dài chủ yếu do chuỗi phụ thuộc tuần tự trên đường găng (101 ngày theo CPM của TH4), không phải do thiếu giờ công. E và phân công không được hạ/đổi chỉ để làm đẹp con số Utilization.

### 3.3. Single Point of Failure (SPOF) và người backup

| Năng lực / gói trọng yếu | Người duy nhất có năng lực chính | Mức độ rủi ro | Người backup | Biện pháp giảm SPOF |
|---|---|---|---|---|
| Trích xuất đặc trưng, huấn luyện, so sánh mô hình (3.2.1, 3.2.2, 3.3.1, 3.3.2) | Chu Văn Minh (ML = 4) | **Cao** — gói lõi, tạo ra sản phẩm D2/D3 mà API và demo phụ thuộc vào | Đỗ Mạnh Hùng (sau G06, G07) | Notebook có README, cố định seed/cấu hình; Hùng chạy lại pipeline độc lập 1 lần trước mốc nghiệm thu 3.3.3. |
| API FastAPI nạp model (4.2.2) | Chu Văn Minh (Hệ thống = 4) | **Cao** | Nguyễn Đình Đạt (sau G02) | Đạt làm 4.2.1 cùng codebase; tài liệu hợp đồng API ở 2.3.2; có kịch bản chạy thử bằng Swagger/CLI. |
| Kiểm thử, báo cáo QA (5.1–5.3) | Đỗ Mạnh Hùng (QA = 4) | Trung bình | Khuất Duy Sơn (sau G04) | Sơn đồng phụ trách 5.1.2, 5.2.1; mẫu ca kiểm thử và log lưu trong repo. |
| Web UI (4.3.1) | Khuất Duy Sơn (UI = 3) | Trung bình | Chu Văn Minh / Nguyễn Đình Đạt (UI = 2) | Phương án thay thế đã có trong WBS: demo bằng API/CLI nếu Web UI trễ. |
| Điều phối, lập lịch, họp (1.3.1, 1.3.3) | Nguyễn Đình Đạt (QLDA = 4) | Thấp | Đỗ Mạnh Hùng (QLDA = 3) | Hùng giữ Change Log và risk register, có thể tạm điều phối khi PM vắng. |
| Phân tích yêu cầu, tài liệu (1.2.1, 2.2.x, 6.1.2) | Khuất Duy Sơn (BA = 4) | Thấp | Nguyễn Đình Đạt, Đỗ Mạnh Hùng (= 3) | Tài liệu dùng chung mẫu Markdown; review chéo qua Pull Request. |

## 4. Quỹ giờ khả dụng (Available Hours)

Do chưa có lịch học/thi và lịch bận cá nhân theo từng người, nhóm thống nhất tạm dùng **16 giờ rảnh mỗi tuần cho mỗi thành viên**. Con số 16 giờ/tuần được hiểu là thời gian còn lại sau lịch học, thi và việc cá nhân; cần từng thành viên xác nhận theo lịch thực tế.

- **Focus Factor:** `0.75` (giả định chung, nằm trong khoảng 0.70–0.80).
- **Thời gian:** 156 ngày ≈ 22.29 tuần (`156 / 7`) theo CR-02 (đề xuất, chờ duyệt); trước đó 8 tuần.
- **Công thức:** `Available Hours = Số tuần × Giờ rảnh/tuần × Focus Factor`.
- **Mỗi thành viên:** `22.29 × 16 × 0.75 = 267.43 giờ khả dụng thực tế` (tính chính xác `156 / 7 × 12`; khung cũ 8 tuần là 96 giờ).
- **Toàn nhóm:** `4 × 267.43 = 1069.71 giờ khả dụng thực tế` (trước Focus Factor: `4 × 22.29 × 16 = 1426.29 giờ`; khung cũ: 384 giờ).

### 4.1. Bảng RBS nhân sự (theo mẫu TH3)

| Thành viên | Vai trò | Giờ rảnh/tuần | Focus Factor | Số tuần | Giờ trước Focus Factor | Available Hours | Căn cứ giờ rảnh |
|---|---|---:|---:|---:|---:|---:|---|
| Nguyễn Đình Đạt | PM | 16 | 0.75 | 22.29 | 356.57 | 267.43 | Giả định; diễn giải ở bảng dưới |
| Khuất Duy Sơn | BA | 16 | 0.75 | 22.29 | 356.57 | 267.43 | Giả định; diễn giải ở bảng dưới |
| Chu Văn Minh | Dev/AI | 16 | 0.75 | 22.29 | 356.57 | 267.43 | Giả định; diễn giải ở bảng dưới |
| Đỗ Mạnh Hùng | QA/PMO | 16 | 0.75 | 22.29 | 356.57 | 267.43 | Giả định; diễn giải ở bảng dưới |
| **Tổng nhóm** |  | **64** | **0.75** | **22.29** | **1426.29** | **1069.71** |  |

Công thức mỗi dòng: `Giờ rảnh/tuần × Focus Factor × Số tuần = 16 × 0.75 × 22.29 = 267.43 giờ` (chưa trừ tuần Tết 01–07/02/2027 còn 50% quỹ giờ, tức giảm 6 giờ/người; tuần bận được tính riêng trong Duration ở TH4). Số liệu này khớp với capacity dùng trong [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md).

**Diễn giải giờ rảnh/tuần (giả định, bình quân toàn khung 156 ngày):**

| Thành viên | Quỹ giờ học tập và làm việc/tuần | Trừ lịch học trên lớp | Trừ tự học và ôn thi môn khác | Trừ việc cá nhân | Giờ rảnh cho dự án/tuần |
|---|---:|---:|---:|---:|---:|
| Nguyễn Đình Đạt | 54 | 20 | 10 | 8 | **16** |
| Khuất Duy Sơn | 52 | 20 | 10 | 6 | **16** |
| Chu Văn Minh | 56 | 22 | 10 | 8 | **16** |
| Đỗ Mạnh Hùng | 52 | 18 | 10 | 8 | **16** |

Cách tính: `Giờ rảnh = Quỹ giờ − Lịch học − Tự học/ôn thi − Việc cá nhân`. Giờ ôn thi được dàn đều ra toàn khung 156 ngày; tuần thi thực tế có thể ít giờ hơn mức 16 giờ và cần bù ở tuần khác.

### 4.2. Đối chiếu Capacity – Demand tổng nhóm

| Chỉ số | Giá trị (giờ) | Nguồn |
|---|---:|---|
| Available Hours toàn nhóm (khung 156 ngày) | 1069.71 | Mục 4.1 |
| Tổng E Bottom-Up 38 gói WBS cấp 3 | 346.00 | [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md) |
| Contingency Reserve 15% | 51.90 | File 02 |
| Giờ đào tạo/Pair Work (mục 3.2), lấy từ reserve | 26.00 | Mục 3.2 |
| Reserve còn lại sau đào tạo | 25.90 | 51.90 − 26 |
| Capacity còn trống sau E + đào tạo | 697.71 | 1069.71 − 346 − 26 |
| Capacity còn trống nếu dùng hết reserve (không còn vượt) | 671.81 | 1069.71 − (346 + 51.90); khung cũ 8 tuần từng vượt 13.90 giờ |

Đây là **capacity giả định** theo khung 156 ngày (CR-02, đề xuất chờ duyệt), không phải số giờ đã trừ lịch học/thi dựa trên thời khóa biểu thực tế và cũng không phải demand. Nếu tuần thi hoặc lịch cá nhân làm giảm thời gian rảnh, phải cập nhật giờ/tuần theo tuần và tính lại trước khi kết luận utilization hoặc cân bằng tải.

## 5. Hạ tầng, phần mềm, Cloud và dữ liệu

### 5.1. Thiết bị và năng lực tính toán

| Tài nguyên | Nhu cầu dự kiến | Hiện trạng xác minh | Phương án dự phòng |
|---|---|---|---|
| Máy cá nhân của 4 thành viên | Chạy IDE, Python, xử lý CSV và kiểm thử API/Web ở quy mô prototype. | Đã có ảnh chụp Settings/DxDiag xác minh cấu hình cả 4 máy ngày 19–21/12/2026 (còn thiếu một số thông số nhỏ, xem bảng dưới). Cần chạy thử pipeline để xác nhận đủ cho huấn luyện. | Dùng mô hình ML nhẹ và xử lý theo batch; đánh giá dữ liệu/mô hình trên máy trước khi chọn phương án GPU. |
| Google Colab | Có thể dùng notebook và GPU miễn phí khi tác vụ cần tăng tốc. | Hồ sơ dự án cho phép dùng hạ tầng miễn phí; tài khoản, hạn mức và GPU hiện có chưa được xác minh. Không cam kết loại GPU hoặc thời lượng runtime. | CPU máy cá nhân hoặc mô hình nhẹ; giảm batch/độ phức tạp. |
| Kaggle | Có thể khai thác dataset công khai; compute chỉ dùng nếu thành viên xác nhận quyền truy cập và hạn mức hiện hành. | Chưa xác nhận tài khoản hoặc quota compute. | Tải dataset công khai phù hợp về môi trường được phép sử dụng; tuân thủ điều khoản nguồn. |
| VPS/hosting/database/thiết bị đo riêng | Không bắt buộc cho prototype theo phạm vi hiện tại. | Chưa có thông tin về tài nguyên sẵn dùng. | Demo cục bộ/hosting miễn phí nếu cần và nếu phù hợp chính sách; không mua dịch vụ khi chưa có phê duyệt thay đổi ngân sách. |

**Cấu hình máy (4/4 máy đã xác minh qua ảnh chụp Settings > Hệ thống > Giới thiệu hoặc DxDiag ngày 19–21/12/2026):**

| Thành viên | Máy | CPU | RAM | GPU/VRAM | Ổ cứng | Hệ điều hành | Việc dự kiến chạy trên máy | Nguồn |
|---|---|---|---:|---|---:|---|---|---|
| Nguyễn Đình Đạt | Lenovo IdeaPad Slim 3 15IRH10 | Intel Core i5-13420H, 2.10 GHz, 8 nhân / 12 luồng* | 16 GB (mức chuẩn hóa kế hoạch); thực tế 24 GB DDR5, 23,7 GB khả dụng, 4800 MT/s | Intel UHD Graphics tích hợp, 128 MB dành riêng, không có GPU rời | 512 GB danh định (Windows hiển thị 477 GB; đã dùng 221 GB, trống 256 GB) | Windows 11 Home Single Language 26H2 | Tài liệu, xử lý đầu vào URL (4.2.1); máy dự phòng RAM lớn khi cần xử lý dữ liệu nặng | Ảnh Settings (Giới thiệu) |
| Khuất Duy Sơn | Lenovo 83LK (Computer Name: SONPC) | Intel Core i5-12450HX, 8 nhân / 12 luồng* | 16 GB (16384 MB) | Intel UHD Graphics tích hợp + **NVIDIA GeForce RTX 3050 6 GB Laptop GPU rời** (6002 MB VRAM, driver 32.0.15.7705) | 512 GB (mức chuẩn hóa kế hoạch; dung lượng trống chưa đo) | Windows 11 Home Single Language 64-bit (build 26300) | Tài liệu, thu thập dữ liệu (3.1.1), giao diện (4.3.1); máy có GPU NVIDIA dùng thử PyTorch/CUDA khi cần | Ảnh DxDiag (System, Display 1, Display 2) |
| Chu Văn Minh | MSI Bravo 15 B7ED | AMD Ryzen 5 7535HS, ~3.3 GHz, 6 nhân / 12 luồng | 16 GB (16384 MB) | AMD Radeon 660M tích hợp + **AMD Radeon RX 6550M rời, 4 GB VRAM** (4050 MB) | 512 GB (mức chuẩn hóa kế hoạch; dung lượng trống chưa đo) | Windows 11 Home Single Language 64-bit (build 26300) | Trích xuất đặc trưng, huấn luyện trên CPU (3.2–3.3), API (4.2.2) | Ảnh DxDiag (System, Display 1, Display 2) |
| Đỗ Mạnh Hùng | COLORFUL XS 22 | Intel Core i5-12450H, ~2.0 GHz, 8 nhân / 12 luồng* | 16 GB (16384 MB) | Intel UHD Graphics tích hợp (128 MB) + **NVIDIA GeForce RTX 3050 Laptop GPU rời, ~4 GB VRAM** (3962 MB, driver 32.0.16.2147) | 512 GB (mức chuẩn hóa kế hoạch; dung lượng trống chưa đo) | Windows 11 Home Single Language 64-bit (build 26300) | Làm sạch dữ liệu (3.1.2), tích hợp, kiểm thử (4.3.2, 5.x) | Ảnh DxDiag (System, Display, Render) |

**Chuẩn hóa để lập kế hoạch:** nhóm thống nhất dùng mức **16 GB RAM và ổ cứng 512 GB cho cả 4 máy** (mức thấp nhất trong 4 máy với RAM; máy của Đạt thực tế 24 GB RAM, ổ hiển thị 477 GB). Dung lượng trống thực tế của Minh, Hùng, Sơn chưa đo; dataset PhiUSIIL chỉ 54,2 MB nên không phải ràng buộc.

\* Số luồng đọc từ ảnh chụp (DxDiag ghi 12 CPUs; Settings ghi Core i5-13420H); số nhân vật lý theo thông số nhà sản xuất CPU, ảnh chụp không ghi.

Nhận định theo cấu hình đã xác minh:
- **Hai máy có GPU NVIDIA (CUDA): Sơn (RTX 3050 6 GB) và Hùng (RTX 3050 Laptop, ~4 GB VRAM)**; đây là hai máy có thể chạy PyTorch trên GPU cục bộ. Máy của Minh có GPU rời AMD RX 6550M 4 GB nhưng hỗ trợ PyTorch trên GPU AMD ở Windows còn hạn chế và chưa kiểm chứng; máy Đạt chỉ dùng CPU/GPU tích hợp. Baseline vẫn **không dựa vào GPU rời** (WBS 3.3.2 do Minh phụ trách; nếu thử PyTorch cần Pair Work Minh – Hùng/Sơn hoặc chạy trên Colab/Kaggle, ghi vào Basis of Estimates).
- Nhóm vẫn ưu tiên mô hình Scikit-learn chạy CPU. Phần huấn luyện (3.3.x) giao cho máy của Minh (Ryzen 5 7535HS, 12 luồng, 16 GB RAM — đủ cho PhiUSIIL 54,2 MB, 235.795 URL). Máy của Đạt (thực tế 24 GB RAM, dù kế hoạch chuẩn hóa 16 GB) là máy dự phòng nếu cần nhiều RAM hơn; máy của Sơn và Hùng là dự phòng nếu cần GPU NVIDIA.
- Nếu thử PyTorch ngoài máy Sơn thì dùng Colab/Kaggle (hạn mức chưa xác minh). Đo thời gian huấn luyện thật tại WBS 3.3.1 để chốt.

### 5.2. Phần mềm, API và dữ liệu

| Loại | Công cụ/nguồn dự kiến trong hồ sơ | Hiện trạng và giới hạn |
|---|---|---|
| Quản lý mã nguồn/công việc | GitHub repository nhánh `nhom6-66httt2`, GitHub Project #3, Issues và Markdown. | Hồ sơ Task 02 ghi nhận Project #3 và các tài khoản thành viên. Chỉ cập nhật estimate/ngày sau khi thống nhất PERT ở tài liệu Task 03. |
| Soạn thảo/thiết kế | VS Code, Markdown, Excel, Draw.io/Mermaid. | Được liệt kê là công cụ dự kiến trong `danhsachnhom.md`; chưa kiểm kê cài đặt theo từng máy. |
| Môi trường và thư viện | Python ≥ 3.10; Scikit-learn và/hoặc PyTorch; Pandas; BeautifulSoup; FastAPI; Node.js ≥ 18.x nếu chọn UI cần Node; HTML/CSS/JS hoặc React/Next.js. | Là lựa chọn theo hồ sơ phạm vi, chưa xác nhận tất cả đã cài hoặc chốt framework/model. Ưu tiên thư viện mã nguồn mở, ghim phiên bản trong môi trường dự án sau khi lựa chọn. |
| API bên thứ ba | Không có API trả phí được yêu cầu trong baseline hiện tại. | Chưa có tài khoản, token, quota hay chi phí API được xác nhận. Không đưa API trả phí vào thiết kế nếu chưa có phê duyệt ngân sách và phương án thay thế. |
| Dữ liệu | Nguồn chính dự kiến: [PhiUSIIL Phishing URL (UCI)](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset). Nguồn bổ sung/thay thế: PhishTank, OpenPhish, Tranco/Alexa, dataset Kaggle công khai; URL Phishing/Legitimate, mục tiêu tối thiểu 10.000 mẫu theo hồ sơ phạm vi. | PhiUSIIL có sẵn nhãn và giấy phép CC BY 4.0 (chi tiết ở mục 5.3), nên không cần gán nhãn thủ công. Khi tải phải lưu lại nguồn/ngày tải/giấy phép; chỉ thu thập HTML thụ động trong giới hạn pháp lý và chính sách dự án. |

### 5.3. Bảng hạ tầng, công cụ và dữ liệu (theo mẫu TH3)

Hạn mức của dịch vụ miễn phí do nhà cung cấp quy định và có thể thay đổi; các con số dưới đây là mức tham khảo công bố chung, **phải được thành viên phụ trách kiểm tra lại trên tài khoản thật** trước khi dùng cho WBS 3.3.x.

| Loại nguồn lực | Chi tiết | Khả năng cung ứng | Giới hạn | Rủi ro khi hết hạn mức / phương án thay thế |
|---|---|---|---|---|
| Máy tính/GPU | 4 máy cá nhân: Đạt 16 GB chuẩn hóa/24 GB thực tế (Intel UHD tích hợp), Minh 16 GB (Ryzen 5 7535HS + Radeon RX 6550M 4 GB), Hùng 16 GB (i5-12450H + NVIDIA RTX 3050 ~4 GB), Sơn 16 GB (i5-12450HX + NVIDIA RTX 3050 6 GB) | **Có** cho CPU; GPU rời ở 3 máy (Sơn, Hùng NVIDIA/CUDA; Minh AMD) | VRAM chỉ 4–6 GB; GPU AMD 4 GB hỗ trợ PyTorch trên Windows chưa kiểm chứng; chưa đo dung lượng trống thực tế | Dùng mô hình Scikit-learn chạy CPU (Random Forest/LightGBM), xử lý theo batch, lưu đặc trưng ra CSV/Parquet; PyTorch (nếu thử) chạy trên máy Sơn/Hùng hoặc Colab/Kaggle |
| Cloud/GPU | Google Colab (miễn phí) | Theo phiên, GPU không được đảm bảo | Phiên có giới hạn thời gian và bị ngắt khi không hoạt động; loại GPU/VRAM thay đổi theo tải | Lưu checkpoint lên Drive; chuyển sang Kaggle hoặc CPU máy cá nhân |
| Cloud/GPU | Kaggle Notebooks (miễn phí) | Hạn mức giờ GPU theo tuần | Giới hạn giờ GPU/tuần và thời gian mỗi phiên; cần xác minh tài khoản | Ưu tiên chạy CPU; chỉ dùng GPU cho 3.3.2 nếu thử PyTorch |
| Cloud/VPS | VPS / database hosting | **Không** dùng trong baseline | Ngân sách 0 VNĐ | Demo FastAPI trên localhost; không thuê VPS nếu chưa có CR được duyệt |
| API/Dữ liệu | **Nguồn chính dự kiến:** [PhiUSIIL Phishing URL (UCI)](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset), DOI [10.1016/j.cose.2023.103545](https://doi.org/10.1016/j.cose.2023.103545) | 235.795 URL có nhãn (134.850 hợp lệ, 100.945 phishing), 54 đặc trưng; CSV 54,2 MB, tải miễn phí | CC BY 4.0, phải ghi nguồn tác giả. Nhãn `1` = hợp lệ, `0` = phishing, cần đổi nếu nhóm quy ước ngược lại. Truy cập 19/12/2026 | Thay bằng PhishTank/OpenPhish kết hợp Tranco, hoặc dataset Kaggle có giấy phép rõ ràng |
| API/Dữ liệu | PhishTank (URL phishing đã xác minh) | Bản tải dữ liệu công khai; số bản ghi theo thời điểm tải | Điều khoản sử dụng và yêu cầu ghi nguồn; có thể cần đăng ký khóa ứng dụng | Thay bằng OpenPhish feed hoặc dataset Kaggle đã gán nhãn |
| API/Dữ liệu | OpenPhish (community feed) | Danh sách URL phishing cập nhật định kỳ | Bản miễn phí giới hạn trường dữ liệu; điều khoản dùng phi thương mại cần xác minh | Thay bằng PhishTank / Kaggle |
| API/Dữ liệu | Tranco list (URL hợp lệ/Legitimate) | Danh sách top domain, tải miễn phí | Chỉ có domain, cần tự ghép URL đầy đủ; ghi rõ ngày tạo danh sách | Dataset Kaggle có sẵn nhãn Legitimate |
| API/Dữ liệu | Dataset Kaggle công khai về Phishing URL | Yêu cầu ≥ 10.000 mẫu có nhãn; dung lượng (MB/GB) ghi khi chốt dataset | Giấy phép khác nhau theo từng dataset (CC0, CC BY, “Unknown”…) | Không dùng dataset có giấy phép “Unknown” nếu không có nguồn gốc rõ ràng |
| API/Dữ liệu | Thu thập HTML/metadata website (3.2.2) | Theo số URL thử nghiệm | Tôn trọng `robots.txt`, timeout, giới hạn tần suất; không truy cập trang yêu cầu đăng nhập | Fallback về đặc trưng chỉ dựa trên URL (3.2.1) |
| API/Dữ liệu | API trả phí (VirusTotal, Google Safe Browsing, LLM…) | **Không** dùng trong baseline | Có hạn mức request; điều khoản sử dụng dữ liệu cần đọc kỹ trước khi dùng | Không phụ thuộc API ngoài; chỉ dùng để đối chiếu thủ công nếu được phép |
| Phần mềm | GitHub (repo, Issues, Project #3) | Miễn phí | Tệp > 100 MB bị chặn; không đẩy dataset/model lớn lên repo | Lưu dataset/model ngoài repo (Drive), chỉ commit script và mô tả nguồn |
| Phần mềm | Python ≥ 3.10, Pandas, Scikit-learn, PyTorch (tùy chọn), BeautifulSoup, FastAPI | Miễn phí, mã nguồn mở | Khác phiên bản giữa các máy gây lỗi tái tạo | Ghim phiên bản trong `requirements.txt` (WBS 4.1.1) |
| Phần mềm | Node.js ≥ 18.x / HTML-CSS-JS hoặc React/Next.js | Miễn phí | Chỉ cần nếu chốt Web UI | Demo bằng Swagger UI/CLI (phương án trong WBS 4.3.1) |
| Phần mềm | VS Code, Excel, Draw.io/Mermaid | Miễn phí / bản sinh viên | Excel cần bản quyền của trường hoặc dùng bản web | Google Sheets / LibreOffice Calc |

> **Ràng buộc hủy thí nghiệm:** PhiUSIIL hiện đáp ứng điều kiện về số mẫu và giấy phép theo trang UCI. Nếu đến hết WBS 3.1.1 nguồn này không dùng được và nhóm không có dataset thay thế có giấy phép rõ ràng đủ ≥ 10.000 mẫu có nhãn, thí nghiệm huấn luyện tương ứng (3.3.x) phải dừng và trình Change Request; nhóm **không tự kết luận dự án khả thi** khi chưa có bằng chứng giấy phép. Tương tự, nếu thu thập HTML (3.2.2) vi phạm điều khoản của website thì loại bỏ nhóm đặc trưng HTML, chỉ giữ đặc trưng URL.

### 5.4. Lựa chọn kỹ thuật cho baseline (nhóm đã thống nhất)

> **Trạng thái:** đề xuất ngày 21/12/2026. Sơn (BA) đồng ý và báo lại rằng Đạt, Minh, Hùng cũng đồng ý (xác nhận trao đổi trong nhóm ngày 21/12/2026; chưa có biên bản hoặc bình luận GitHub kèm theo, nên nên lưu lại ảnh chụp tin nhắn làm minh chứng). Mọi lựa chọn bám phạm vi hiện hành, ngân sách 0 VNĐ và CPU/máy cá nhân; chưa có số đo Accuracy/F1 nào của mô hình, các chỉ tiêu chỉ được xác nhận sau WBS 3.3.x.

| Hạng mục | Đề xuất cho baseline | Lý do | Phương án thay thế |
|---|---|---|---|
| Dataset chính | PhiUSIIL (UCI), đã tải và kiểm tra (mục 7.5) | Có nhãn, CC BY 4.0, 235.795 mẫu, 54,2 MB | PhishTank/OpenPhish/Tranco hoặc Kaggle nếu cần kiểm thử ngoài miền |
| Làm sạch và chia dữ liệu | Khử `425` URL trùng; chia stratified train/valid/test (ví dụ 70/15/15), cố định `random_state`; ưu tiên chia theo `Domain` để tránh rò rỉ | Tránh đánh giá lạc quan do trùng/rò rỉ | Chia stratified thường nếu chia theo `Domain` làm lệch tỉ lệ nhãn |
| Đặc trưng | Ưu tiên đặc trưng tính được trực tiếp từ chuỗi URL (3.2.1); đặc trưng HTML (3.2.2) là tùy chọn, có fallback về URL-only. Tại 3.2.1 phải kiểm từng cột PhiUSIIL có tái tạo được lúc API chạy hay không | API (D4) phải tính đặc trưng thời gian thực; cột nào không tái tạo được thì không dùng để huấn luyện | Dùng đủ đặc trưng HTML nếu API được phép tải trang và đạt thời gian phản hồi |
| Mô hình | Scikit-learn chạy CPU: Logistic Regression (mốc so sánh), Random Forest, và LightGBM hoặc XGBoost; chọn theo F1 và FPR trên tập valid | Nằm trong D3, huấn luyện được trên máy cá nhân, không cần GPU | PyTorch chỉ thử ở 3.3.2 nếu còn dư địa (máy Sơn/Hùng có CUDA, hoặc Colab/Kaggle) |
| Môi trường | Python ≥ 3.10 (ưu tiên 3.11), Pandas, Scikit-learn, FastAPI + Uvicorn, BeautifulSoup, joblib, pytest; ghim phiên bản trong `requirements.txt` (4.1.1) | Thư viện mở, phù hợp 4 máy Windows | Không có |
| Web UI (D5) | HTML/CSS/JS thuần, FastAPI phục vụ tệp tĩnh; Swagger UI là phương án dự phòng | Không cần Node.js hay build; cả 4 máy chạy giống nhau; đúng "giao diện web đơn giản" của phạm vi | React/Next.js chỉ khi cả nhóm có người đủ kỹ năng (cần Node ≥ 18) |
| Triển khai/API ngoài | Chạy `localhost`; không VPS, không API trả phí | Ngân sách 0 VNĐ | Cần CR ngân sách nếu muốn khác |
| Chỉ số đánh giá | Accuracy, Precision, Recall, F1, FPR và thời gian phản hồi API | Theo D6 | Không có |

**Cần nhóm xử lý trước khi chốt:** tài liệu hiện có hai bộ chỉ tiêu khác nhau: `01_tong_quan_va_muc_tieu.md` ghi Accuracy ≥ 95% và F1 ≥ 0.94, còn `02_tuyen_bo_pham_vi.md` ghi Accuracy ≥ 92%, F1 ≥ 90% và FPR ≤ 5%. Cần thống nhất một bộ chỉ tiêu (qua quy trình thay đổi nếu sửa tài liệu phạm vi) trước khi đo ở WBS 3.3.x.

## 6. Ngân sách và quỹ dự phòng

Ràng buộc ngân sách của hồ sơ phạm vi là **0 VNĐ**; phương án cơ sở chỉ sử dụng phần mềm mã nguồn mở, máy cá nhân và dịch vụ miễn phí.

| Khoản mục | Ngân sách cơ sở (VNĐ) | Cách kiểm soát |
|---|---:|---|
| Cloud/GPU | 0 | Chỉ dùng quota miễn phí nếu được xác nhận; không nâng cấp trả phí nếu chưa duyệt. |
| API/hosting/tên miền/database | 0 | Không sử dụng dịch vụ trả phí trong baseline. |
| Phần mềm và thư viện | 0 | Ưu tiên công cụ mã nguồn mở/miễn phí theo điều khoản sử dụng. |
| Dữ liệu, khảo sát, in ấn | 0 | Dùng nguồn dữ liệu công khai hợp pháp; khoản chi phát sinh phải được thống nhất trước. |
| **Tổng chi phí trực tiếp cơ sở** | **0** | Ràng buộc chi phí bằng 0 VNĐ trong hồ sơ phạm vi. |
| **Dự phòng rủi ro (15% × chi phí trực tiếp cơ sở)** | **0** | Mức 15% nằm trong khung 10–20%; nếu có thay đổi ngân sách được phê duyệt, tính lại reserve = 15% × chi phí trực tiếp sau điều chỉnh. |

Chi phí nhân công không nằm trong bảng trên vì không phải tiền chi ra. Phần quy đổi giả định được lập tại mục 6 của [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md): `346.00 giờ × 60.000 VNĐ = 20.760.000 VNĐ`; gồm dự phòng 15% là `397.90 giờ × 60.000 VNĐ = 23.874.000 VNĐ`. Đây là ước tính học thuật, không làm thay đổi ràng buộc chi tiền 0 VNĐ.

## 7. Việc cần xác nhận trước khi khóa baseline

1. Mỗi thành viên xác nhận lại 16 giờ rảnh/tuần, lịch thi và tuần có lịch bận; điều chỉnh capacity nếu thực tế khác giả định.
2. Cấu hình máy của cả 4 thành viên đã thay bằng số liệu thật ở mục 5.1 (chuẩn hóa 16 GB RAM, ổ 512 GB). Còn thiếu: dung lượng trống thực tế của Minh, Hùng, Sơn — bổ sung trước khi bắt đầu huấn luyện (WBS 3.3.1).
3. Xác nhận tài khoản/quota Colab hoặc Kaggle và những công cụ thực tế đã cài; không ghi quota GPU như tài nguyên chắc chắn khi chưa kiểm tra.
4. Thành viên tự chấm Skill Matrix kèm minh chứng; người backup đề xuất ở mục 3.3 xác nhận đồng ý nhận vai trò.
5. Duyệt PhiUSIIL làm dataset chính, tải và kiểm tra dữ liệu tại WBS 3.1.1 (Issue #17); chốt thư viện, framework UI và model sau khi đối chiếu WBS, phạm vi và hạn mức miễn phí.
   - **Đã tải và kiểm tra tệp dữ liệu (21/12/2026):** tệp `data.csv` từ UCI (`archive.ics.uci.edu/static/public/967/data.csv`), `56.854.345 byte` (≈ 54,22 MiB), SHA-256 `a236549cd369cd80bd478ff8e1779cbf44c58d5c3f79f7a51a1adbed7d06d1c6`. Đọc bằng script: `235.795` dòng, `56` cột (có `FILENAME`, `URL`, `label`), nhãn `1` = `134.850` dòng và nhãn `0` = `100.945` dòng (khớp mô tả UCI `134.850` hợp pháp và `100.945` lừa đảo), `0` dòng thiếu hoặc lỗi cột. Giấy phép CC BY 4.0 xác nhận trên trang UCI.
   - **Lưu ý trước khi huấn luyện:** (a) UCI không mô tả ý nghĩa giá trị cột `label`; số lượng gợi ý `1` là hợp pháp, cần kiểm tra bài báo gốc trước khi tính Recall cho lớp lừa đảo; (b) có `425` URL trùng, cần khử trùng trước khi chia train/test để tránh rò rỉ dữ liệu.
   - **Đã thống nhất (21/12/2026):** nhóm đồng ý PhiUSIIL làm dataset chính, Scikit-learn chạy CPU, FastAPI và Web UI HTML/CSS/JS thuần theo mục 5.4. **Còn lại:** thống nhất một bộ chỉ tiêu Accuracy/F1/FPR (hiện hai tài liệu TH1 ghi khác nhau) và phiên bản thư viện cụ thể tại WBS 4.1.1.
