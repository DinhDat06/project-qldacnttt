# Tuyên Bố Phạm Vi Dự Án (Project Scope Statement)

## 1. Thông Tin Chung

- **Tên dự án:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm thực hiện:** `nhom6-66httt2`
- **Lớp học phần:** QLDACNTT-66HTTT2
- **Giảng viên hướng dẫn:** Cuong Do
- **Người phụ trách tài liệu:** Khuất Duy Sơn (MSV: 2451160822) — Vai trò: Business Analyst (BA)

---

## 2. Mô Tả Phạm Vi Sản Phẩm (Product Scope Description)

Dự án tập trung nghiên cứu, thiết kế và xây dựng hệ thống ứng dụng trí tuệ nhân tạo (AI/Machine Learning/Deep Learning) nhằm tự động phân tích, trích xuất đặc trưng và phân loại URL cũng như nội dung website để phát hiện các trang web lừa đảo (Phishing) với độ chính xác cao và thời gian phản hồi nhanh. Hệ thống cung cấp API dịch vụ (FastAPI) và giao diện người dùng (Web UI / Extension demo) cho phép kiểm tra tính an toàn của đường dẫn theo thời gian thực.

---

## 3. Danh Mục Sản Phẩm Bàn Giao (Deliverables)

| Mã | Tên Sản Phẩm Bàn Giao | Mô Tả Chi Tiết | Định Dạng / Công Cụ |
| :-: | :--- | :--- | :--- |
| **D1** | **Bộ hồ sơ quản lý phạm vi dự án** | Bao gồm `danhsachnhom.md`, tổng quan & mục tiêu SMART, tuyên bố phạm vi, WBS & từ điển WBS, ma trận RACI & quy trình kiểm soát thay đổi. | Markdown (`.md`), Mermaid |
| **D2** | **Bộ dữ liệu đã tiền xử lý & trích xuất đặc trưng** | Tập dữ liệu URL/website sạch (Phishing & Legitimate), đã cân bằng, loại bỏ trùng lặp và trích xuất đầy đủ các nhóm đặc trưng (Lexical, Host/Domain, HTML/Content). | CSV / Parquet, Python scripts |
| **D3** | **Mô hình AI/ML phát hiện Phishing** | Các mô hình học máy/học sâu được huấn luyện, tinh chỉnh siêu tham số và đánh giá (Random Forest, XGBoost, LightGBM hoặc Neural Network) kèm tệp trọng số mô hình tốt nhất. | `.pkl` / `.joblib` / `.pt`, Jupyter Notebook |
| **D4** | **Hệ thống Backend API** | Dịch vụ RESTful API nhận đầu vào là URL, thực hiện trích xuất đặc trưng thời gian thực và trả về kết quả dự đoán (An toàn / Lừa đảo) kèm xác suất tin cậy. | Python (FastAPI), Swagger UI |
| **D5** | **Giao diện người dùng (Web UI)** | Giao diện web trực quan cho phép người dùng nhập URL cần kiểm tra, xem kết quả phân loại, mức độ rủi ro và các dấu hiệu cảnh báo chính. | HTML/CSS/JS hoặc React/Next.js |
| **D6** | **Báo cáo kiểm thử & tài liệu hướng dẫn** | Báo cáo kết quả kiểm thử (Accuracy, Precision, Recall, F1-Score, thời gian phản hồi API), tài liệu hướng dẫn cài đặt và vận hành hệ thống. | Markdown (`.md`) / PDF |

---

## 4. Tiêu Chí Nghiệm Thu (Acceptance Criteria)

Mỗi sản phẩm bàn giao chỉ được xem là hoàn thành khi đáp ứng đầy đủ các tiêu chí sau:

1. **Về tài liệu quản lý dự án (D1):**
   - Đầy đủ 4 tài liệu trong thư mục `01-pham-vi-du-an/` theo đúng cấu trúc quy định.
   - Không có mâu thuẫn giữa mục tiêu, phạm vi, WBS và phân công RACI.
2. **Về dữ liệu và mô hình AI (D2, D3):**
   - Bộ dữ liệu huấn luyện/kiểm thử có kích thước tối thiểu 10.000 mẫu URL (cân bằng hợp lý giữa nhãn Phishing và Legitimate).
   - Mô hình đạt các chỉ số tối thiểu trên tập kiểm thử độc lập: **Accuracy ≥ 92%**, **F1-Score ≥ 90%**, **False Positive Rate (FPR) ≤ 5%**.
3. **Về hệ thống API và giao diện (D4, D5):**
   - API hoạt động ổn định, xử lý đúng định dạng đầu vào/đầu ra, có xử lý ngoại lệ (URL không hợp lệ, trang web không phản hồi/timeout).
   - Thời gian phản hồi trung bình cho một lượt kiểm tra URL ≤ 3 giây (đối với trích xuất đặc trưng cơ bản) hoặc ≤ 5 giây (nếu có thu thập nội dung trang).
   - Giao diện Web hiển thị rõ ràng trạng thái kết quả (An toàn / Nguy hiểm / Nghi ngờ) và dễ sử dụng trên trình duyệt phổ biến.
4. **Về kiểm thử và bàn giao (D6):**
   - Toàn bộ mã nguồn chạy được theo đúng hướng dẫn cài đặt trên môi trường chuẩn (Python ≥ 3.10, Node.js ≥ 18.x).

---

## 5. Ranh Giới Phạm Vi (In-Scope & Out-of-Scope)

### 5.1. Trong phạm vi (In-Scope)

- Thu thập, làm sạch và chuẩn hóa bộ dữ liệu URL Phishing và URL hợp pháp từ các nguồn công khai (như PhishTank, OpenPhish, Tranco/Alexa, Kaggle).
- Nghiên cứu và trích xuất đặc trưng từ cấu trúc URL (Lexical features), thông tin tên miền/WHOIS/SSL và đặc trưng cơ bản từ mã nguồn HTML.
- Huấn luyện, so sánh và lựa chọn mô hình AI/ML tối ưu cho bài toán phân loại nhị phân (Phishing vs. Legitimate).
- Xây dựng Backend API bằng FastAPI và giao diện Web đơn giản để demo kiểm tra URL trực tiếp.
- Lập hồ sơ quản lý dự án theo chuẩn học phần QLDACNTT (Phạm vi, WBS, RACI, Kiểm soát thay đổi).

### 5.2. Ngoài phạm vi (Out-of-Scope)

- Không xây dựng hệ thống tường lửa, proxy chặn truy cập ở cấp độ mạng doanh nghiệp (ISP/Enterprise Firewall) hay tích hợp trực tiếp vào hệ điều hành.
- Không phát triển ứng dụng di động native (iOS/Android).
- Không xử lý các dạng tấn công mạng khác ngoài Phishing URL/Website (ví dụ: Malware nhị phân, DDoS, SQL Injection, lừa đảo qua giọng nói/SMS không chứa URL).
- Không triển khai hệ thống trên hạ tầng Cloud quy mô lớn (chịu tải hàng triệu request/giây); hệ thống chỉ triển khai ở mức độ thử nghiệm/demo cục bộ hoặc server học thuật.
- Không thu thập dữ liệu cá nhân nhạy cảm của người dùng cuối.

---

## 6. Giả Định Và Ràng Buộc (Assumptions & Constraints)

### 6.1. Giả định (Assumptions)

- Các nguồn dữ liệu mở (PhishTank, OpenPhish, bộ dữ liệu Kaggle) tiếp tục truy cập ổn định trong thời gian thực hiện dự án.
- Các thành viên trong nhóm có đủ thiết bị cá nhân đáp ứng cấu hình tối thiểu để huấn luyện mô hình học máy và chạy thử nghiệm hệ thống.
- Giảng viên hướng dẫn sẵn sàng phản hồi, góp ý định kỳ theo tiến độ học phần.
- Các thư viện mã nguồn mở (Scikit-learn, PyTorch, FastAPI, Pandas, BeautifulSoup) tương thích tốt với Python ≥ 3.10.

### 6.2. Ràng Buộc (Constraints)

- **Thời gian:** Dự án phải hoàn thành đúng tiến độ các mốc nộp bài của học phần QLDACNTT-66HTTT2.
- **Ngân sách:** Chi phí bằng 0 VNĐ; chỉ sử dụng công cụ, thư viện mã nguồn mở và hạ tầng tính toán miễn phí (máy cá nhân, Google Colab).
- **Nhân lực:** Nhóm gồm 4 thành viên, thực hiện song song với các môn học khác nên thời gian dành cho dự án bị giới hạn theo tuần.
- **Kỹ thuật & Pháp lý:** Không thực hiện các hành vi quét/tấn công trái phép vào máy chủ bên thứ ba; việc thu thập nội dung HTML chỉ thực hiện ở mức đọc thụ động, tôn trọng `robots.txt` và giới hạn tần suất truy vấn.
