
# 01. Tổng quan và mục tiêu dự án

## 1. Thông tin chung
**Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)

**Nhóm:** nhom6-66httt2

**Giảng viên hướng dẫn:** Cuong Do

**Thành viên phụ trách:** Nguyễn Đình Đạt

## 2. Bối cảnh và bài toán thực tiễn
**Bối cảnh:** Trong bối cảnh chuyển đổi số mạnh mẽ, các cuộc tấn công giả mạo (Phishing) thông qua URL và website giả mạo ngân hàng, ví điện tử, cổng thanh toán, dịch vụ công và mạng xã hội ngày càng gia tăng về cả số lượng lẫn mức độ tinh vi. Đối tượng chịu ảnh hưởng trực tiếp là người dùng phổ thông, sinh viên, nhân viên văn phòng và các tổ chức/doanh nghiệp có giao dịch trực tuyến. Việc không kịp thời nhận diện các đường dẫn độc hại dễ dẫn đến lộ lọt thông tin cá nhân, mất tài khoản và thiệt hại tài chính nghiêm trọng, do đó cần có một công cụ hỗ trợ kiểm tra và cảnh báo tự động theo thời gian thực.

**Bài toán cần giải quyết:** Tự động phân loại một URL/website là an toàn (`Legitimate`) hay lừa đảo (`Phishing`) dựa trên đặc trưng URL, tên miền và nội dung trang web. Cách tiếp cận truyền thống như danh sách đen (Blacklist) thường bị động và bỏ sót các đường dẫn lừa đảo mới tạo (Zero-day) hoặc ngụy trang tinh vi; vì vậy cần ứng dụng AI để học đặc trưng và cảnh báo sớm theo thời gian thực.

## 3. Mục tiêu dự án theo SMART
| Tiêu chí | Mục tiêu cụ thể của dự án |
|---|---|
| Specific – Cụ thể | Xây dựng hệ thống prototype gồm mô hình AI phân loại URL/website phishing, API backend (FastAPI) và giao diện web cho phép người dùng cuối nhập URL để kiểm tra mức độ an toàn, xem kết quả phân loại và lý do cảnh báo cơ bản. |
| Measurable – Đo lường được | **Ngưỡng nghiệm thu bắt buộc** (theo Mục 4 `02_tuyen_bo_pham_vi.md`): Accuracy >= 92%, F1-score >= 90%, FPR <= 5% trên tập kiểm thử độc lập; thời gian phản hồi trung bình <= 3 giây (phân tích đặc trưng URL) và <= 5 giây (khi kết hợp nội dung trang web). **Mục tiêu phấn đấu:** Accuracy >= 95%, F1-score >= 0.94, phản hồi < 2 giây với phân tích URL. |
| Achievable – Khả thi | Khả thi nhờ sử dụng các bộ dữ liệu công khai uy tín (như PhishTank, OpenPhish, Tranco/Alexa), mã nguồn mở Python (Scikit-learn, PyTorch, FastAPI), cùng sự phân công rõ ràng cho 4 thành viên nhóm `nhom6-66httt2` (PM, BA, Dev/AI, QA/PMO) dưới sự hướng dẫn của GVHD Cuong Do. |
| Relevant – Phù hợp | Giải quyết trực tiếp nhu cầu phòng chống tấn công Phishing tại Việt Nam và quốc tế, đồng thời đáp ứng đúng định hướng đề tài Nghiên cứu Khoa học (NCKH) và yêu cầu thực hành quản lý dự án học phần QLDACNTT-66HTTT2. |
| Time-bound – Có thời hạn | Hoàn thành toàn bộ phạm vi dự án trong 156 ngày (≈ 22,29 tuần) kể từ `01/12/2026`, hạn chót `05/05/2027` (kế hoạch baseline hoàn thành `10/03/2027`, dự trữ `56 ngày`, gia hạn theo CR-02 từ hạn gốc `14/02/2027` = `76 ngày`), chia thành 4 mốc hoàn thành chính: `02/01/2027` (Khởi tạo & thiết kế), `21/01/2027` (Dữ liệu & mô hình AI), `15/02/2027` (API & giao diện Web), `10/03/2027` (Kiểm thử, báo cáo & bàn giao). |

## 4. Sản phẩm cốt lõi dự kiến
**Sản phẩm:** Hệ thống/Prototype web hỗ trợ phát hiện tự động URL và website lừa đảo (Phishing Detection System), tích hợp mô hình Học máy/Học sâu (Machine Learning/Deep Learning) thông qua dịch vụ RESTful API.

**Người dùng mục tiêu:**
- Người dùng Internet phổ thông (sinh viên, nhân viên văn phòng, người thường xuyên giao dịch trực tuyến) cần kiểm tra nhanh độ an toàn của đường dẫn lạ trước khi truy cập.
- Quản trị viên hệ thống, chuyên viên an toàn thông tin ở mức cơ bản hoặc giảng viên/sinh viên nghiên cứu tham khảo mô hình phát hiện Phishing.

**Đầu vào và đầu ra:**
- **Đầu vào:** Chuỗi URL do người dùng nhập trực tiếp trên giao diện web hoặc gửi qua API (hỗ trợ kiểm tra đơn lẻ hoặc theo danh sách ngắn).
- **Đầu ra:** Nhãn phân loại (`An toàn / Legitimate` hoặc `Lừa đảo / Phishing`), điểm xác suất rủi ro (Risk Score từ 0% đến 100%), mức độ cảnh báo (Thấp / Trung bình / Cao) và một số chỉ dấu giải thích (như độ dài URL bất thường, ký tự đặc biệt, thiếu chứng chỉ HTTPS, tên miền mới hoặc nghi vấn giả mạo).

## 5. Các bên liên quan chính (Stakeholders)
| Bên liên quan | Vai trò/mối quan tâm | Mức độ ảnh hưởng | Cách phối hợp dự kiến |
|---|---|---|---|
| Giảng viên hướng dẫn – Cuong Do | Hướng dẫn, góp ý và đánh giá đề tài | Cao | Báo cáo tiến độ định kỳ 1–2 tuần/lần, xin phản hồi và phê duyệt các mốc tài liệu quan trọng qua GitHub/buổi hướng dẫn. |
| Nhóm trưởng – Nguyễn Đình Đạt | Điều phối nhóm và tổng hợp tài liệu | Cao | Phân công nhiệm vụ, theo dõi tiến độ từng thành viên qua GitHub/bảng công việc và tổng hợp hồ sơ nộp đúng hạn. |
| Thành viên dự án (Khuất Duy Sơn, Chu Văn Minh, Đỗ Mạnh Hùng) | Phân tích, xây dựng và kiểm thử sản phẩm | Cao | Họp nhóm hàng tuần, phối hợp chéo giữa BA – Dev/AI – QA qua Git/Discord/Zalo và kiểm tra chéo (peer review) trước khi hoàn thành mỗi mốc. |
| Người dùng mục tiêu | Sử dụng/đánh giá khả năng nhận diện URL, website đáng ngờ | Trung bình | Tham gia trải nghiệm thử nghiệm prototype ở giai đoạn kiểm thử (UAT) và đóng góp phản hồi về giao diện, tốc độ và độ tin cậy của cảnh báo. |

## 6. Phạm vi và tiêu chí thành công tóm tắt
**Phạm vi dự kiến:**
- **Trong phạm vi (In-Scope):** Lập kế hoạch và quản lý dự án; thu thập, làm sạch và trích xuất đặc trưng từ dữ liệu URL/website; huấn luyện, so sánh và tối ưu mô hình AI phát hiện Phishing; xây dựng Backend API (FastAPI) và giao diện Web kiểm tra URL; kiểm thử độ chính xác, hiệu năng và viết báo cáo tổng kết NCKH.
- **Ngoài phạm vi (Out-of-Scope):** Chưa triển khai tích hợp trực tiếp thành tiện ích mở rộng trình duyệt (Browser Extension) quy mô lớn, chưa xây dựng hệ thống chặn lưu lượng mạng (Firewall/Proxy) cấp doanh nghiệp và chưa hỗ trợ quét sâu mã độc trong tệp tin.

**Tiêu chí thành công:**
- Hoàn thiện đầy đủ bộ tài liệu phạm vi dự án (`01_tong_quan_va_muc_tieu.md`, `02_tuyen_bo_pham_vi.md`, `03_wbs_phan_ra_cong_viec.md`, `04_raci_va_kiem_soat_pham_vi.md`) và được GVHD thông qua (đồng bộ trực tiếp với tài liệu tuyên bố phạm vi).
- Mô hình AI đạt ngưỡng bắt buộc Accuracy >= 92%, F1-score >= 90%, FPR <= 5% trên tập kiểm thử độc lập (mục tiêu phấn đấu: Accuracy >= 95%, F1-score >= 0.94).
- Hệ thống prototype (Web + API) hoạt động ổn định, xử lý đúng đầu vào/đầu ra, thời gian phản hồi trung bình <= 3 giây (URL) và <= 5 giây (có nội dung trang), vượt qua toàn bộ ca kiểm thử chức năng trọng yếu.
- Hoàn thành báo cáo NCKH và sản phẩm demo đúng thời hạn đề ra.

**Mốc thời gian:** *(đã cập nhật theo CR-02: ngày 0 = `01/12/2026`, khung 156 ngày, hạn `05/05/2027`)*
- **Thời gian bắt đầu:** `01/12/2026`
- **Thời gian kết thúc dự kiến:** `10/03/2027` theo baseline; hạn chót `05/05/2027` (tổng khung 156 ngày ≈ 22,29 tuần; dự trữ dự án 56 ngày).
- **Các mốc chính (Milestones):** *(các nhóm WBS chạy chồng lấp theo mạng phụ thuộc; mốc là ngày hoàn thành nhóm)*
  - *Mốc 1 (`02/01/2027`):* Hoàn thiện hồ sơ khởi tạo và bộ tài liệu quản lý phạm vi, khảo sát và thiết kế (WBS 1–2).
  - *Mốc 2 (`21/01/2027`):* Hoàn thành thu thập, tiền xử lý dữ liệu và huấn luyện, đánh giá mô hình AI (WBS 3).
  - *Mốc 3 (`15/02/2027`):* Hoàn thành xây dựng Backend API, giao diện Web prototype và tích hợp (WBS 4).
  - *Mốc 4 (`10/03/2027`):* Kiểm thử hệ thống, lấy phản hồi người dùng thử nghiệm, hoàn thiện báo cáo và nghiệm thu đề tài (WBS 5–6).

> *Ghi chú:* Khung thời gian được điều chỉnh bởi CR-02 (đề xuất, chờ duyệt) — xem `04_raci_va_kiem_soat_pham_vi.md`.
