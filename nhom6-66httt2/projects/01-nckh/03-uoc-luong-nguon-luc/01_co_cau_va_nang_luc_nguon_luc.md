# 01. Cơ Cấu Và Năng Lực Nguồn Lực

## 1. Thông tin và căn cứ

- **Dự án:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm:** `nhom6-66httt2` — lớp `QLDACNTT-66HTTT2`
- **Thời lượng lập kế hoạch:** 8 tuần, theo hồ sơ tổng quan dự án.
- **Thành viên:** lấy theo `danhsachnhom.md`. Tên “Chu Minh” được chuẩn hóa thành **Chu Văn Minh** theo hồ sơ nhóm.
- **Căn cứ:** hồ sơ thành viên, tuyên bố phạm vi, WBS, RACI và tài liệu cấu hình GitHub Project của Task 01/02.

> **Trạng thái số liệu:** Vai trò và phạm vi dự án được lấy từ hồ sơ. Nhóm chưa cung cấp lịch học/thi, số giờ rảnh đã xác minh, cấu hình thiết bị, tài khoản Cloud hay kết quả tự chấm kỹ năng. Vì vậy, bảng giờ dưới đây là **giả định lập kế hoạch đồng đều theo yêu cầu**, còn Skill Matrix là **đánh giá sơ bộ theo vai trò được giao**, không phải kết quả kiểm tra hoặc xác nhận năng lực cá nhân. Cần các thành viên rà soát trước khi dùng làm baseline chính thức.

## 2. RBS — Cấu trúc phân rã nguồn lực

| Mã RBS | Nhóm nguồn lực | Nguồn lực cần cho dự án | Đơn vị / cách theo dõi | Trạng thái và lưu ý |
|---|---|---|---|---|
| 1 | **Nhân lực** | 4 thành viên: PM (Nguyễn Đình Đạt), BA (Khuất Duy Sơn), Dev/AI (Chu Văn Minh), QA/PMO (Đỗ Mạnh Hùng). Cả nhóm phối hợp họp, rà soát và tích hợp; phân công chi tiết theo WBS/RACI. | Person-hours theo WBS và từng thành viên. | Danh tính, vai trò có trong hồ sơ; phân bổ giờ khả dụng bên dưới là giả định đều nhau. |
| 2 | **Hạ tầng tính toán & thiết bị** | Máy tính cá nhân để soạn tài liệu, lập trình, xử lý dữ liệu và chạy thử; GPU/CPU máy cá nhân nếu phù hợp; Colab miễn phí dự phòng cho notebook/huấn luyện; Kaggle có thể dùng làm nguồn dữ liệu công khai. | CPU/RAM/GPU và dung lượng máy; giờ GPU; dung lượng dữ liệu (GB); tài khoản/nền tảng. | Chưa có cấu hình máy của thành viên và chưa xác nhận quyền truy cập/tài nguyên Cloud. Không giả định có GPU rời, VPS, database hosting hay thiết bị thu thập riêng. |
| 3 | **Phần mềm, API & dữ liệu** | GitHub repository/Project #3; công cụ tài liệu và sơ đồ; Python và thư viện xử lý dữ liệu/ML; FastAPI; Web UI theo phạm vi; các nguồn URL Phishing/Legitimate công khai. | Tài khoản; phiên bản/phạm vi sử dụng; số mẫu và dung lượng dataset; API/token nếu phát sinh. | Hồ sơ nêu GitHub, Markdown, VS Code, Excel, Draw.io/Mermaid; Python ≥ 3.10, Scikit-learn/PyTorch, Pandas, BeautifulSoup, FastAPI và HTML/CSS/JS hoặc React/Next.js. Chưa xác nhận cài đặt thực tế, lựa chọn frontend/model cuối cùng hoặc API trả phí. |
| 4 | **Ngân sách & dự phòng** | Chi phí trực tiếp Cloud/API/hosting/tên miền/khảo sát/in ấn; giá trị quy đổi nhân công nếu nhóm và giảng viên thống nhất; dự phòng rủi ro. | VNĐ; cập nhật khi có khoản chi hoặc thay đổi phạm vi được duyệt. | Ràng buộc Task 01 là **chi phí tiền mặt 0 VNĐ**, dùng phần mềm mã nguồn mở và hạ tầng miễn phí. Dự phòng được lập 15% chi phí trực tiếp cơ sở; với cơ sở hiện tại bằng 0 VNĐ thì dự phòng tính ra 0 VNĐ, không phải nguồn tiền đã được cấp. Nhân công chưa quy đổi tiền do chưa có đơn giá thống nhất. |

### 2.1. Phân rã nhân lực theo vai trò

| Thành viên | Tài khoản GitHub ghi trong hồ sơ Task 02 | Vai trò chính | Năng lực/đóng góp dự kiến theo hồ sơ |
|---|---|---|---|
| Nguyễn Đình Đạt | `DinhDat06` | PM | Điều phối, kế hoạch, theo dõi mốc và tổng hợp hồ sơ. |
| Khuất Duy Sơn | `SonKhuat080706` | BA | Phân tích phạm vi/yêu cầu; hỗ trợ nghiên cứu và dữ liệu; phụ trách Web UI theo RACI. |
| Chu Văn Minh | `minhhihi01` | Dev/AI | Nghiên cứu và xây dựng pipeline dữ liệu, mô hình AI, API và tích hợp kỹ thuật. |
| Đỗ Mạnh Hùng | `glitchez1761` | QA/PMO | RACI, kiểm soát thay đổi, kế hoạch và thực thi kiểm thử, theo dõi rủi ro/chất lượng. |

Phân công theo vai trò không thay thế bảng effort theo từng gói WBS cấp 3. Bảng này mô tả nguồn lực và năng lực dự kiến; demand PERT phải được trình bày ở tài liệu `02_bang_uoc_luong_pert_wbs.md`.

## 3. Skill Matrix sơ bộ

Thang điểm: **1** = mới làm quen/cần hướng dẫn sát; **2** = kiến thức cơ bản; **3** = có thể thực hiện phần việc thông thường với hỗ trợ; **4** = tự thực hiện và hỗ trợ người khác; **5** = chuyên sâu/có thể hướng dẫn. Các mức **chưa được thành viên tự chấm**, chỉ là giả định ban đầu dựa trên vai trò và phân công trong hồ sơ.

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

## 4. Quỹ giờ khả dụng (Available Hours)

Do chưa có lịch học/thi và lịch bận cá nhân theo từng người, nhóm tạm dùng **6 giờ rảnh mỗi tuần cho mỗi thành viên**, theo yêu cầu phân bổ đồng đều. Con số 6 giờ/tuần được hiểu là thời gian còn lại sau lịch học, thi và việc cá nhân; cần từng thành viên xác nhận theo lịch thực tế.

- **Focus Factor:** `0.75` (giả định chung, nằm trong khoảng 0.70–0.80).
- **Thời gian:** 8 tuần theo kế hoạch dự án.
- **Công thức:** `Available Hours = Số tuần × Giờ rảnh/tuần × Focus Factor`.
- **Mỗi thành viên:** `8 × 16 × 0.75 = 96 giờ khả dụng thực tế`.
- **Toàn nhóm:** `4 × 128 = 384 giờ khả dụng thực tế`.

| Thành viên | Giờ rảnh giả định (giờ/tuần) | Số tuần | Focus Factor | Giờ trước Focus Factor | Available Hours |
|---|---:|---:|---:|---:|---:|
| Nguyễn Đình Đạt | 16 | 8 | 0.75 | 48 | 96 |
| Khuất Duy Sơn | 16 | 8 | 0.75 | 48 | 96 |
| Chu Văn Minh | 16 | 8 | 0.75 | 48 | 96 |
| Đỗ Mạnh Hùng | 16 | 8 | 0.75 | 48 | 96 |
| **Tổng nhóm** | **48** | **8** | **0.75** | **192** | **384** |

Đây là **capacity giả định**, không phải số giờ đã trừ lịch học/thi dựa trên thời khóa biểu thực tế và cũng không phải demand. Nếu tuần thi hoặc lịch cá nhân làm giảm thời gian rảnh, phải cập nhật giờ/tuần theo tuần và tính lại trước khi kết luận utilization hoặc cân bằng tải.

## 5. Hạ tầng, phần mềm, Cloud và dữ liệu

### 5.1. Thiết bị và năng lực tính toán

| Tài nguyên | Nhu cầu dự kiến | Hiện trạng xác minh | Phương án dự phòng |
|---|---|---|---|
| Máy cá nhân của 4 thành viên | Chạy IDE, Python, xử lý CSV và kiểm thử API/Web ở quy mô prototype. | Chưa thu thập CPU, RAM, GPU, hệ điều hành hoặc dung lượng trống; không thể kết luận cấu hình có đáp ứng huấn luyện hay không. | Dùng mô hình ML nhẹ và xử lý theo batch; đánh giá dữ liệu/mô hình trên máy trước khi chọn phương án GPU. |
| Google Colab | Có thể dùng notebook và GPU miễn phí khi tác vụ cần tăng tốc. | Hồ sơ dự án cho phép dùng hạ tầng miễn phí; tài khoản, hạn mức và GPU hiện có chưa được xác minh. Không cam kết loại GPU hoặc thời lượng runtime. | CPU máy cá nhân hoặc mô hình nhẹ; giảm batch/độ phức tạp. |
| Kaggle | Có thể khai thác dataset công khai; compute chỉ dùng nếu thành viên xác nhận quyền truy cập và hạn mức hiện hành. | Chưa xác nhận tài khoản hoặc quota compute. | Tải dataset công khai phù hợp về môi trường được phép sử dụng; tuân thủ điều khoản nguồn. |
| VPS/hosting/database/thiết bị đo riêng | Không bắt buộc cho prototype theo phạm vi hiện tại. | Chưa có thông tin về tài nguyên sẵn dùng. | Demo cục bộ/hosting miễn phí nếu cần và nếu phù hợp chính sách; không mua dịch vụ khi chưa có phê duyệt thay đổi ngân sách. |

### 5.2. Phần mềm, API và dữ liệu

| Loại | Công cụ/nguồn dự kiến trong hồ sơ | Hiện trạng và giới hạn |
|---|---|---|
| Quản lý mã nguồn/công việc | GitHub repository nhánh `nhom6-66httt2`, GitHub Project #3, Issues và Markdown. | Hồ sơ Task 02 ghi nhận Project #3 và các tài khoản thành viên. Chỉ cập nhật estimate/ngày sau khi thống nhất PERT ở tài liệu Task 03. |
| Soạn thảo/thiết kế | VS Code, Markdown, Excel, Draw.io/Mermaid. | Được liệt kê là công cụ dự kiến trong `danhsachnhom.md`; chưa kiểm kê cài đặt theo từng máy. |
| Môi trường và thư viện | Python ≥ 3.10; Scikit-learn và/hoặc PyTorch; Pandas; BeautifulSoup; FastAPI; Node.js ≥ 18.x nếu chọn UI cần Node; HTML/CSS/JS hoặc React/Next.js. | Là lựa chọn theo hồ sơ phạm vi, chưa xác nhận tất cả đã cài hoặc chốt framework/model. Ưu tiên thư viện mã nguồn mở, ghim phiên bản trong môi trường dự án sau khi lựa chọn. |
| API bên thứ ba | Không có API trả phí được yêu cầu trong baseline hiện tại. | Chưa có tài khoản, token, quota hay chi phí API được xác nhận. Không đưa API trả phí vào thiết kế nếu chưa có phê duyệt ngân sách và phương án thay thế. |
| Dữ liệu | PhishTank, OpenPhish, Tranco/Alexa và/hoặc dataset Kaggle công khai; URL Phishing/Legitimate, mục tiêu tối thiểu 10.000 mẫu theo hồ sơ phạm vi. | Chưa chốt nguồn cụ thể, phiên bản, điều khoản sử dụng, dung lượng tải hoặc công sức gán nhãn. Ưu tiên dataset có nhãn sẵn và lưu lại nguồn/ngày tải/giấy phép; chỉ thu thập HTML thụ động trong giới hạn pháp lý và chính sách dự án. |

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

Quỹ giờ khả dụng không được quy đổi thành chi phí nhân công ở bảng này vì hồ sơ chưa quy định đơn giá/định mức lương giả định. Nếu môn học yêu cầu dự toán nhân công quy đổi, nhóm cần thống nhất đơn giá giả định theo vai trò, ghi rõ đây là chi phí cơ hội/ước tính học thuật và không làm thay đổi ràng buộc chi tiền 0 VNĐ nếu chưa được phê duyệt.

## 7. Việc cần xác nhận trước khi khóa baseline

1. Mỗi thành viên xác nhận lại 6 giờ rảnh/tuần, lịch thi và tuần có lịch bận; điều chỉnh capacity nếu thực tế khác giả định.
2. Từng thành viên cung cấp cấu hình CPU/RAM/GPU/hệ điều hành và dung lượng trống đủ để đánh giá khả năng xử lý dataset.
3. Xác nhận tài khoản/quota Colab hoặc Kaggle và những công cụ thực tế đã cài; không ghi quota GPU như tài nguyên chắc chắn khi chưa kiểm tra.
4. Thành viên tự chấm Skill Matrix kèm minh chứng; nhóm chỉ định backup cho ML/data, API, UI và QA.
5. Chốt dataset, license, kích thước/dung lượng, thư viện, framework UI và model sau khi đối chiếu WBS, phạm vi và hạn mức miễn phí.
