# 03. Phân Rã Công Việc (WBS) Và Từ Điển WBS

## 1. Thông Tin Chung

- **Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm thực hiện:** `nhom6-66httt2` (Lớp học phần: `QLDACNTT-66HTTT2`)
- **Giảng viên hướng dẫn:** Cuong Do
- **Thành viên phụ trách tài liệu:** Chu Văn Minh (MSV: `2451160810` — Thành viên `Dev/AI`)
- **Tài liệu tham chiếu:**
  - `README.md` (Quy chuẩn kho lưu trữ, cấu trúc thư mục và quy trình nộp bài)
  - `nhom6-66httt2/danhsachnhom.md` (Danh sách thành viên, vai trò, nhiệm vụ và công nghệ dự kiến)
  - `01_tong_quan_va_muc_tieu.md` (Khung tổng quan và mục tiêu dự án)
  - `02_tuyen_bo_pham_vi.md` (Tuyên bố phạm vi dự án)
  - `04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI và kiểm soát thay đổi phạm vi)

> [!NOTE]
> **Ghi chú về hiện trạng đồng bộ tài liệu:** Tại thời điểm lập WBS, tệp `01_tong_quan_va_muc_tieu.md` mới ở dạng khung mẫu (chưa điền số liệu mục tiêu SMART, sản phẩm đầu ra cụ thể, mốc thời gian), còn `02_tuyen_bo_pham_vi.md` và `04_raci_va_kiem_soat_pham_vi.md` chưa có nội dung. Do đó, các hạng mục liên quan đến phạm vi kỹ thuật chi tiết, ngưỡng đo lường nghiệm thu và phân công RACI chi tiết được đánh dấu **[Cần xác nhận từ nhóm]** để cập nhật đồng bộ sau khi nhóm hoàn thiện các tài liệu 01, 02 và 04.

---

## PHẦN 1: CÂY WBS (WORK BREAKDOWN STRUCTURE)

### 1.1. Quy ước đánh mã WBS

- **Cấp 0 (`0.0`):** Toàn bộ dự án.
- **Cấp 1 (`1.0` – `6.0`):** Các nhóm công việc / giai đoạn chính của dự án.
- **Cấp 2 (`X.Y`):** Các hạng mục sản phẩm hoặc nhóm hoạt động thành phần thuộc cấp 1.
- **Cấp 3 (`X.Y.Z`):** Các gói công việc (Work Packages) ở cấp thấp nhất, làm cơ sở cho Từ điển WBS, ước lượng tiến độ và ánh xạ ma trận RACI.

### 1.2. Sơ đồ cây phân rã công việc (3 cấp)

```text
0.0 Hệ thống tự động phát hiện URL và website lừa đảo (Phishing) ứng dụng AI
├── 1.0 Khởi tạo và Quản lý dự án
│   ├── 1.1 Khởi tạo dự án và tổ chức nhóm
│   │   ├── 1.1.1 Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (danhsachnhom.md)
│   │   ├── 1.1.2 Xây dựng tài liệu Tổng quan và Mục tiêu SMART (01_tong_quan_va_muc_tieu.md)
│   │   └── 1.1.3 Xác định và phân tích các bên liên quan (Stakeholders)
│   ├── 1.2 Hoạch định và Kiểm soát phạm vi dự án
│   │   ├── 1.2.1 Xây dựng Tuyên bố phạm vi dự án (02_tuyen_bo_pham_vi.md)
│   │   ├── 1.2.2 Xây dựng Cây WBS và Từ điển WBS (03_wbs_phan_ra_cong_viec.md)
│   │   └── 1.2.3 Xây dựng Ma trận RACI và Quy trình kiểm soát phạm vi (04_raci_va_kiem_soat_pham_vi.md)
│   └── 1.3 Quản lý tiến độ, rủi ro và điều phối thực hiện
│       ├── 1.3.1 Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện
│       ├── 1.3.2 Nhận diện, theo dõi và xử lý rủi ro dự án
│       └── 1.3.3 Tổ chức họp nhóm định kỳ và báo cáo tiến độ với GVHD
│
├── 2.0 Khảo sát, Phân tích yêu cầu và Thiết kế hệ thống
│   ├── 2.1 Nghiên cứu tổng quan và cơ sở lý thuyết (NCKH)
│   │   ├── 2.1.1 Khảo sát thực trạng tấn công Phishing và các giải pháp phát hiện hiện có
│   │   └── 2.1.2 Nghiên cứu các thuật toán AI (Machine Learning / Deep Learning) phát hiện URL và website lừa đảo
│   ├── 2.2 Phân tích yêu cầu hệ thống
│   │   ├── 2.2.1 Đặc tả yêu cầu chức năng của hệ thống phát hiện Phishing
│   │   └── 2.2.2 Xác định yêu cầu phi chức năng (độ chính xác, hiệu năng, bảo mật)
│   └── 2.3 Thiết kế kiến trúc hệ thống
│       ├── 2.3.1 Thiết kế kiến trúc tổng thể hệ thống (Pipeline AI, Backend API, Giao diện người dùng)
│       └── 2.3.2 Thiết kế luồng xử lý dữ liệu đầu vào/đầu ra và đặc tả giao tiếp API
│
├── 3.0 Dữ liệu và Xây dựng mô hình AI
│   ├── 3.1 Thu thập và Tiền xử lý dữ liệu
│   │   ├── 3.1.1 Thu thập tập dữ liệu URL và website hợp lệ / Phishing
│   │   └── 3.1.2 Làm sạch, chuẩn hóa, gán nhãn và phân chia tập Train/Validation/Test
│   ├── 3.2 Trích xuất đặc trưng (Feature Engineering)
│   │   ├── 3.2.1 Trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host)
│   │   └── 3.2.2 Trích xuất đặc trưng nội dung website / HTML / Chứng chỉ SSL
│   └── 3.3 Huấn luyện và Đánh giá mô hình AI
│       ├── 3.3.1 Huấn luyện mô hình cơ sở (Baseline) bằng Machine Learning (Scikit-learn)
│       ├── 3.3.2 Thử nghiệm và tinh chỉnh mô hình nâng cao bằng Deep Learning (PyTorch)
│       └── 3.3.3 Đánh giá so sánh các mô hình và đóng gói mô hình tối ưu
│
├── 4.0 Phát triển và Tích hợp hệ thống phần mềm
│   ├── 4.1 Thiết lập môi trường phát triển và cấu trúc mã nguồn
│   │   ├── 4.1.1 Cài đặt môi trường thực thi Python (FastAPI, thư viện AI) và Node.js
│   │   └── 4.1.2 Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm
│   ├── 4.2 Xây dựng Backend API phát hiện Phishing
│   │   ├── 4.2.1 Xây dựng API tiếp nhận URL/website và tiền xử lý dữ liệu đầu vào (FastAPI)
│   │   └── 4.2.2 Tích hợp mô hình AI suy luận (Inference) và trả kết quả phân loại
│   └── 4.3 Xây dựng Giao diện người dùng (Web Prototype)
│       ├── 4.3.1 Thiết kế và xây dựng giao diện kiểm tra URL/website (Node.js)
│       └── 4.3.2 Kết nối giao diện người dùng với Backend API
│
├── 5.0 Kiểm thử và Đảm bảo chất lượng
│   ├── 5.1 Lập kế hoạch và Kịch bản kiểm thử
│   │   ├── 5.1.1 Xây dựng kế hoạch kiểm thử tổng thể (Test Plan)
│   │   └── 5.1.2 Xây dựng bộ ca kiểm thử (Test Cases) và tập dữ liệu kiểm thử độc lập
│   ├── 5.2 Thực thi kiểm thử hệ thống
│   │   ├── 5.2.1 Kiểm thử chức năng API, giao diện và tích hợp đầu-cuối
│   │   └── 5.2.2 Kiểm thử hiệu năng, độ trễ và độ chính xác mô hình trên mẫu thực tế
│   └── 5.3 Xử lý lỗi và Đánh giá nghiệm thu
│       ├── 5.3.1 Ghi nhận, khắc phục lỗi (Bug fixing) và kiểm thử hồi quy
│       └── 5.3.2 Đối chiếu kết quả thực tế với tiêu chí nghiệm thu phạm vi dự án
│
└── 6.0 Hoàn thiện tài liệu, Bàn giao và Đóng dự án
    ├── 6.1 Hoàn thiện báo cáo đồ án và tài liệu hướng dẫn
    │   ├── 6.1.1 Tổng hợp báo cáo tổng kết đề tài NCKH / đồ án
    │   └── 6.1.2 Hoàn thiện hướng dẫn cài đặt và thực thi mã nguồn / demo
    └── 6.2 Nghiệm thu, Thuyết trình và Đóng gói bàn giao
        ├── 6.2.1 Chuẩn bị slide thuyết trình và kịch bản demo sản phẩm
        └── 6.2.2 Rà soát kho lưu trữ theo checklist học phần và hoàn tất bàn giao cho GVHD
```

### 1.3. Bảng tổng hợp cấu trúc WBS

| Mã WBS | Cấp | Mã cha | Tên hạng mục / Gói công việc | Trạng thái phạm vi |
| :---: | :---: | :---: | :--- | :--- |
| **0.0** | **0** | — | **Hệ thống tự động phát hiện URL và website lừa đảo (Phishing) ứng dụng AI** | Đã xác định từ tên đề tài |
| **1.0** | **1** | 0.0 | **Khởi tạo và Quản lý dự án** | Đã xác định |
| 1.1 | 2 | 1.0 | Khởi tạo dự án và tổ chức nhóm | Đã xác định |
| 1.1.1 | 3 | 1.1 | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`) | Đã hoàn thành / có trong `danhsachnhom.md` |
| 1.1.2 | 3 | 1.1 | Xây dựng tài liệu Tổng quan và Mục tiêu SMART (`01_tong_quan_va_muc_tieu.md`) | Đang thực hiện (mới có khung mẫu) |
| 1.1.3 | 3 | 1.1 | Xác định và phân tích các bên liên quan (Stakeholders) | Cần hoàn thiện chi tiết ở tài liệu 01 |
| 1.2 | 2 | 1.0 | Hoạch định và Kiểm soát phạm vi dự án | Đã xác định |
| 1.2.1 | 3 | 1.2 | Xây dựng Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md`) | Cần hoàn thiện ở tài liệu 02 |
| 1.2.2 | 3 | 1.2 | Xây dựng Cây WBS và Từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | Đang thực hiện |
| 1.2.3 | 3 | 1.2 | Xây dựng Ma trận RACI và Quy trình kiểm soát phạm vi (`04_raci_va_kiem_soat_pham_vi.md`) | Cần hoàn thiện ở tài liệu 04 |
| 1.3 | 2 | 1.0 | Quản lý tiến độ, rủi ro và điều phối thực hiện | Đã xác định |
| 1.3.1 | 3 | 1.3 | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện | Cần xác nhận mốc thời gian từ tài liệu 01 |
| 1.3.2 | 3 | 1.3 | Nhận diện, theo dõi và xử lý rủi ro dự án | Cần xác nhận vị trí lưu hồ sơ rủi ro |
| 1.3.3 | 3 | 1.3 | Tổ chức họp nhóm định kỳ và báo cáo tiến độ với GVHD | Cần xác nhận tần suất họp nhóm |
| **2.0** | **1** | 0.0 | **Khảo sát, Phân tích yêu cầu và Thiết kế hệ thống** | Đã xác định theo tên đề tài |
| 2.1 | 2 | 2.0 | Nghiên cứu tổng quan và cơ sở lý thuyết (NCKH) | Đã xác định |
| 2.1.1 | 3 | 2.1 | Khảo sát thực trạng tấn công Phishing và các giải pháp phát hiện hiện có | Đã xác định |
| 2.1.2 | 3 | 2.1 | Nghiên cứu các thuật toán AI (Machine Learning / Deep Learning) phát hiện URL và website lừa đảo | Đã xác định |
| 2.2 | 2 | 2.0 | Phân tích yêu cầu hệ thống | Đã xác định |
| 2.2.1 | 3 | 2.2 | Đặc tả yêu cầu chức năng của hệ thống phát hiện Phishing | Cần xác nhận phạm vi chi tiết ở tài liệu 02 |
| 2.2.2 | 3 | 2.2 | Xác định yêu cầu phi chức năng (độ chính xác, hiệu năng, bảo mật) | Cần xác nhận chỉ số mục tiêu ở tài liệu 01 & 02 |
| 2.3 | 2 | 2.0 | Thiết kế kiến trúc hệ thống | Đã xác định |
| 2.3.1 | 3 | 2.3 | Thiết kế kiến trúc tổng thể hệ thống (Pipeline AI, Backend API, Giao diện người dùng) | Cần xác nhận thành phần UI từ tài liệu 02 |
| 2.3.2 | 3 | 2.3 | Thiết kế luồng xử lý dữ liệu đầu vào/đầu ra và đặc tả giao tiếp API | Cần xác nhận chi tiết đầu vào/đầu ra ở tài liệu 01 |
| **3.0** | **1** | 0.0 | **Dữ liệu và Xây dựng mô hình AI** | Đã xác định theo đề tài & `danhsachnhom.md` |
| 3.1 | 2 | 3.0 | Thu thập và Tiền xử lý dữ liệu | Đã xác định |
| 3.1.1 | 3 | 3.1 | Thu thập tập dữ liệu URL và website hợp lệ / Phishing | Cần xác nhận nguồn & quy mô dữ liệu |
| 3.1.2 | 3 | 3.1 | Làm sạch, chuẩn hóa, gán nhãn và phân chia tập Train/Validation/Test | Cần xác nhận tỷ lệ chia & tiêu chuẩn dữ liệu |
| 3.2 | 2 | 3.0 | Trích xuất đặc trưng (Feature Engineering) | Đã xác định |
| 3.2.1 | 3 | 3.2 | Trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host) | Đã xác định theo bài toán URL Phishing |
| 3.2.2 | 3 | 3.2 | Trích xuất đặc trưng nội dung website / HTML / Chứng chỉ SSL | Cần xác nhận phạm vi phân tích website |
| 3.3 | 2 | 3.0 | Huấn luyện và Đánh giá mô hình AI | Đã xác định |
| 3.3.1 | 3 | 3.3 | Huấn luyện mô hình cơ sở (Baseline) bằng Machine Learning (Scikit-learn) | Phù hợp công nghệ dự kiến ở `danhsachnhom.md` |
| 3.3.2 | 3 | 3.3 | Thử nghiệm và tinh chỉnh mô hình nâng cao bằng Deep Learning (PyTorch) | Cần xác nhận phạm vi sử dụng PyTorch |
| 3.3.3 | 3 | 3.3 | Đánh giá so sánh các mô hình và đóng gói mô hình tối ưu | Cần xác nhận ngưỡng chỉ số nghiệm thu |
| **4.0** | **1** | 0.0 | **Phát triển và Tích hợp hệ thống phần mềm** | Cần xác nhận mức độ triển khai mã nguồn |
| 4.1 | 2 | 4.0 | Thiết lập môi trường phát triển và cấu trúc mã nguồn | Đã xác định |
| 4.1.1 | 3 | 4.1 | Cài đặt môi trường thực thi Python (FastAPI, thư viện AI) và Node.js | Dự kiến theo mục 4.1 `danhsachnhom.md` |
| 4.1.2 | 3 | 4.1 | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm | Theo `README.md` và `danhsachnhom.md` |
| 4.2 | 2 | 4.0 | Xây dựng Backend API phát hiện Phishing | Phù hợp định hướng FastAPI ở `danhsachnhom.md` |
| 4.2.1 | 3 | 4.2 | Xây dựng API tiếp nhận URL/website và tiền xử lý dữ liệu đầu vào (FastAPI) | Cần xác nhận đặc tả API |
| 4.2.2 | 3 | 4.2 | Tích hợp mô hình AI suy luận (Inference) và trả kết quả phân loại | Cần xác nhận định dạng kết quả đầu ra |
| 4.3 | 2 | 4.0 | Xây dựng Giao diện người dùng (Web Prototype) | Cần xác nhận có làm giao diện web hay không |
| 4.3.1 | 3 | 4.3 | Thiết kế và xây dựng giao diện kiểm tra URL/website (Node.js) | Cần xác nhận theo ghi chú *"nếu có giao diện web"* |
| 4.3.2 | 3 | 4.3 | Kết nối giao diện người dùng với Backend API | Phụ thuộc vào `4.3.1` (cần xác nhận) |
| **5.0** | **1** | 0.0 | **Kiểm thử và Đảm bảo chất lượng** | Đã xác định |
| 5.1 | 2 | 5.0 | Lập kế hoạch và Kịch bản kiểm thử | Đã xác định |
| 5.1.1 | 3 | 5.1 | Xây dựng kế hoạch kiểm thử tổng thể (Test Plan) | Đã xác định |
| 5.1.2 | 3 | 5.1 | Xây dựng bộ ca kiểm thử (Test Cases) và tập dữ liệu kiểm thử độc lập | Cần xác nhận bộ tiêu chí kiểm thử |
| 5.2 | 2 | 5.0 | Thực thi kiểm thử hệ thống | Đã xác định |
| 5.2.1 | 3 | 5.2 | Kiểm thử chức năng API, giao diện và tích hợp đầu-cuối | Phụ thuộc phạm vi giao diện tại `4.3` |
| 5.2.2 | 3 | 5.2 | Kiểm thử hiệu năng, độ trễ và độ chính xác mô hình trên mẫu thực tế | Cần xác nhận ngưỡng độ trễ & độ chính xác |
| 5.3 | 2 | 5.0 | Xử lý lỗi và Đánh giá nghiệm thu | Đã xác định |
| 5.3.1 | 3 | 5.3 | Ghi nhận, khắc phục lỗi (Bug fixing) và kiểm thử hồi quy | Đã xác định |
| 5.3.2 | 3 | 5.3 | Đối chiếu kết quả thực tế với tiêu chí nghiệm thu phạm vi dự án | Cần đồng bộ với tài liệu 02 |
| **6.0** | **1** | 0.0 | **Hoàn thiện tài liệu, Bàn giao và Đóng dự án** | Đã xác định theo `README.md` |
| 6.1 | 2 | 6.0 | Hoàn thiện báo cáo đồ án và tài liệu hướng dẫn | Đã xác định |
| 6.1.1 | 3 | 6.1 | Tổng hợp báo cáo tổng kết đề tài NCKH / đồ án | Đã xác định |
| 6.1.2 | 3 | 6.1 | Hoàn thiện hướng dẫn cài đặt và thực thi mã nguồn / demo | Theo mục 4 `danhsachnhom.md` |
| 6.2 | 2 | 6.0 | Nghiệm thu, Thuyết trình và Đóng gói bàn giao | Đã xác định |
| 6.2.1 | 3 | 6.2 | Chuẩn bị slide thuyết trình và kịch bản demo sản phẩm | Theo mục 3 `README.md` |
| 6.2.2 | 3 | 6.2 | Rà soát kho lưu trữ theo checklist học phần và hoàn tất bàn giao cho GVHD | Theo mục 8 `README.md` |

---

## PHẦN 2: TỪ ĐIỂN WBS (WBS DICTIONARY)

Từ điển WBS dưới đây mô tả chi tiết toàn bộ **38 gói công việc cấp 3 (cấp thấp nhất)** từ `1.1.1` đến `6.2.2`.

> [!IMPORTANT]
> Đối với cột **Người / Vai trò phụ trách**: các tài liệu thuộc Nhiệm vụ 01 (`danhsachnhom.md`, `01`, `02`, `03`, `04`) đã được gán người phụ trách trực tiếp theo `danhsachnhom.md`. Với các gói công việc chuyên môn ở giai đoạn sau, vai trò được gán **theo vai trò dự kiến trong `danhsachnhom.md`** (`PM`, `BA`, `Dev/AI`, `QA/PMO`) và cần được xác nhận chính thức trong `04_raci_va_kiem_soat_pham_vi.md`.

### 2.1. Nhóm công việc 1.0 — Khởi tạo và Quản lý dự án

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1.1.1** | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`) | Tạo nhánh làm việc riêng `nhom6-66httt2`, tạo cấu trúc thư mục nhóm và điền đầy đủ thông tin thành viên, vai trò, tỷ lệ đóng góp, cấu trúc bàn giao và công nghệ dự kiến. | Nhánh `nhom6-66httt2` và tệp `nhom6-66httt2/danhsachnhom.md`. | Đúng cú pháp tên nhánh/thư mục theo `README.md`; có đủ 4 thành viên, mã sinh viên, vai trò, email, danh mục tài liệu bàn giao và được cả nhóm thống nhất. | **Nguyễn Đình Đạt** — Nhóm trưởng (PM) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.1.2** | Xây dựng tài liệu Tổng quan và Mục tiêu SMART (`01_tong_quan_va_muc_tieu.md`) | Mô tả bối cảnh thực tiễn, bài toán phát hiện Phishing, mục tiêu SMART, sản phẩm cốt lõi, người dùng mục tiêu, đầu vào/đầu ra, tiêu chí thành công tóm tắt và các mốc thời gian chính. | Tệp `01_tong_quan_va_muc_tieu.md` đã điền hoàn chỉnh. | Không còn phần giữ chỗ (`[...]`, `[Điền]`); mục tiêu đạt đủ 5 tiêu chí SMART; thống nhất với `danhsachnhom.md` và `02_tuyen_bo_pham_vi.md`. | **Nguyễn Đình Đạt** — Nhóm trưởng (PM) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.1.3** | Xác định và phân tích các bên liên quan (Stakeholders) | Liệt kê các bên liên quan (GVHD, Nhóm trưởng, Thành viên nhóm, Người dùng mục tiêu), đánh giá mức độ ảnh hưởng và xây dựng phương án phối hợp tương ứng. | Bảng phân tích Stakeholders hoàn chỉnh trong `01_tong_quan_va_muc_tieu.md` (Mục 5). | Đầy đủ vai trò/mối quan tâm, mức độ ảnh hưởng và cách phối hợp cụ thể cho từng đối tượng; không còn ô `[Điền]`. | **Nguyễn Đình Đạt** — Nhóm trưởng (PM) *(Phối hợp các thành viên; xác nhận thêm trong tài liệu 04)* |
| **1.2.1** | Xây dựng Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md`) | Xác định danh mục sản phẩm bàn giao (Deliverables), tiêu chí nghiệm thu tổng thể, phạm vi trong dự án (In-Scope), phạm vi ngoài dự án (Out-of-Scope), các giả định và ràng buộc của dự án. | Tệp `02_tuyen_bo_pham_vi.md` hoàn chỉnh. | Phân định rõ In-Scope và Out-of-Scope; tiêu chí nghiệm thu định lượng và kiểm chứng được; đồng bộ với `01` và `03`. | **Khuất Duy Sơn** — Thành viên (BA) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.2.2** | Xây dựng Cây WBS và Từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | Phân rã toàn bộ công việc dự án tối thiểu 3 cấp không trùng lặp, đánh mã chuẩn và mô tả đầy đủ các gói công việc cấp thấp nhất trong Từ điển WBS. | Tệp `03_wbs_phan_ra_cong_viec.md` hoàn chỉnh. | Đạt tối thiểu 3 cấp; mã WBS duy nhất; 100% gói công việc cấp thấp nhất có đủ thông tin trong Từ điển WBS và thống nhất với tài liệu `01`, `02`, `04`. | **Chu Văn Minh** — Thành viên (Dev/AI) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.2.3** | Xây dựng Ma trận RACI và Quy trình kiểm soát phạm vi (`04_raci_va_kiem_soat_pham_vi.md`) | Ánh xạ các gói công việc WBS với 4 vai trò/thành viên theo RACI và thiết lập quy trình tiếp nhận, đánh giá, phê duyệt thay đổi phạm vi (Change Control). | Tệp `04_raci_va_kiem_soat_pham_vi.md` hoàn chỉnh. | Mọi gói công việc WBS cấp thấp nhất đều có đủ phân công R/A (mỗi dòng có đúng 1 `A` và ít nhất 1 `R`); quy trình kiểm soát thay đổi có các bước và ngưỡng phê duyệt rõ ràng. | **Đỗ Mạnh Hùng** — Thành viên (QA/PMO) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.3.1** | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện | Dựa trên WBS để ước lượng thời gian, lập lịch trình (Gantt/bảng tiến độ), xác định đường găng và theo dõi tiến độ thực tế theo từng tuần/giai đoạn. | Tài liệu/bảng kế hoạch tiến độ dự án *(vị trí lưu trữ cần xác nhận: `projects/01-nckh/` hay `docs/02_ke_hoach/`)*. | Bao phủ toàn bộ gói công việc trong WBS; có ngày bắt đầu, kết thúc và mốc kiểm tra rõ ràng **[Cần xác nhận mốc thời gian từ tài liệu 01]**. | **PM (Nguyễn Đình Đạt)** chủ trì, cả nhóm phối hợp *(Cần xác nhận trong tài liệu 04)* |
| **1.3.2** | Nhận diện, theo dõi và xử lý rủi ro dự án | Xác định các rủi ro kỹ thuật (dữ liệu thiếu/nhiễu, mô hình overfitting, API chậm) và rủi ro quản lý (trễ hạn, xung đột Git), đánh giá xác suất/mức độ ảnh hưởng và đề xuất phương án ứng phó. | Sổ đăng ký rủi ro (Risk Register) *(vị trí lưu trữ cần xác nhận theo cấu trúc nhóm)*. | Mỗi rủi ro có mô tả, mức độ ưu tiên, biện pháp phòng ngừa/giảm thiểu và người theo dõi; được cập nhật định kỳ trong quá trình thực hiện. | **QA/PMO (Đỗ Mạnh Hùng)** phối hợp **PM (Nguyễn Đình Đạt)** *(Cần xác nhận trong tài liệu 04)* |
| **1.3.3** | Tổ chức họp nhóm định kỳ và báo cáo tiến độ với GVHD | Tổ chức họp nhóm rà soát tiến độ, giải quyết vướng mắc, ghi biên bản họp và tổng hợp báo cáo gửi Giảng viên hướng dẫn (Cuong Do). | Biên bản họp nhóm và báo cáo tiến độ định kỳ. | Biên bản ghi rõ ngày họp, thành phần tham dự, công việc đã xong, vướng mắc và đầu việc tiếp theo **[Cần xác nhận tần suất họp nhóm]**. | **PM (Nguyễn Đình Đạt)** *(Cần xác nhận trong tài liệu 04)* |

---

### 2.2. Nhóm công việc 2.0 — Khảo sát, Phân tích yêu cầu và Thiết kế hệ thống

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **2.1.1** | Khảo sát thực trạng tấn công Phishing và các giải pháp phát hiện hiện có | Thu thập tài liệu khoa học, báo cáo bảo mật về hình thức giả mạo URL/website và phân tích ưu/nhược điểm của các phương pháp truyền thống (Blacklist, Heuristic) so với AI. | Báo cáo khảo sát hiện trạng và tổng quan tài liệu liên quan (Literature Review). | Trình bày rõ bối cảnh bài toán, phân loại được các dạng Phishing phổ biến, chỉ ra khoảng trống nghiên cứu có trích dẫn nguồn đáng tin cậy. | **BA (Khuất Duy Sơn)** phối hợp **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **2.1.2** | Nghiên cứu các thuật toán AI (Machine Learning / Deep Learning) phát hiện URL và website lừa đảo | Nghiên cứu và đối chiếu các mô hình học máy (Random Forest, XGBoost, SVM, Logistic Regression...) và học sâu (CNN/LSTM/Transformer trên chuỗi URL...) phù hợp với bài toán. | Tài liệu phân tích và đề xuất danh sách mô hình AI thử nghiệm. | Chỉ rõ ưu/nhược điểm, yêu cầu dữ liệu và độ phù hợp của từng thuật toán với công nghệ dự kiến (`Scikit-learn` / `PyTorch`). | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **2.2.1** | Đặc tả yêu cầu chức năng của hệ thống phát hiện Phishing | Xác định chi tiết các chức năng hệ thống cần đáp ứng (tiếp nhận URL/website, phân tích đặc trưng, trả kết quả phân loại Phishing/An toàn, điểm tin cậy hoặc giải thích cơ bản nếu có). | Tài liệu đặc tả yêu cầu chức năng (Functional Requirements / Use Cases). | Đầy đủ luồng xử lý đầu vào/đầu ra, điều kiện biên và thống nhất với mục In-Scope trong `02_tuyen_bo_pham_vi.md` **[Cần xác nhận phạm vi chức năng từ tài liệu 02]**. | **BA (Khuất Duy Sơn)** *(Cần xác nhận trong tài liệu 04)* |
| **2.2.2** | Xác định yêu cầu phi chức năng (độ chính xác, hiệu năng, bảo mật) | Định nghĩa các chỉ số chất lượng hệ thống: chỉ số mô hình (Accuracy, Precision, Recall, F1-score), thời gian phản hồi, tính ổn định và an toàn khi kiểm tra URL độc hại. | Danh mục yêu cầu phi chức năng trong tài liệu đặc tả yêu cầu. | Các yêu cầu phải đo lường được bằng con số cụ thể **[Cần xác nhận ngưỡng chỉ số mục tiêu từ tài liệu 01 & 02]**. | **BA (Khuất Duy Sơn)** phối hợp **QA/PMO (Đỗ Mạnh Hùng)** *(Cần xác nhận trong tài liệu 04)* |
| **2.3.1** | Thiết kế kiến trúc tổng thể hệ thống (Pipeline AI, Backend API, Giao diện người dùng) | Vẽ sơ đồ kiến trúc tổng thể thể hiện mối liên kết giữa mô-đun tiền xử lý/trích xuất đặc trưng, mô hình AI, tầng Backend (`FastAPI`) và tầng Giao diện (`Node.js` nếu có). | Tài liệu thiết kế kiến trúc hệ thống (kèm sơ đồ Mermaid / Draw.io). | Sơ đồ thể hiện rõ các thành phần, công nghệ sử dụng và luồng tương tác **[Cần xác nhận có triển khai thành phần Giao diện Web hay không]**. | **Dev/AI (Chu Văn Minh)** phối hợp **BA (Khuất Duy Sơn)** *(Cần xác nhận trong tài liệu 04)* |
| **2.3.2** | Thiết kế luồng xử lý dữ liệu đầu vào/đầu ra và đặc tả giao tiếp API | Đặc tả cấu trúc request/response JSON của API (ví dụ: trường URL đầu vào, nhãn dự đoán, xác suất/mức độ rủi ro, thông báo lỗi) và luồng dữ liệu qua bộ trích xuất đặc trưng. | Tài liệu đặc tả giao tiếp API (API Specification) và sơ đồ luồng dữ liệu (DFD/Sequence). | Định nghĩa rõ kiểu dữ liệu, mã trạng thái HTTP, quy tắc xử lý lỗi đầu vào không hợp lệ và được cả nhóm thống nhất trước khi lập trình. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |

---

### 2.3. Nhóm công việc 3.0 — Dữ liệu và Xây dựng mô hình AI

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **3.1.1** | Thu thập tập dữ liệu URL và website hợp lệ / Phishing | Tìm kiếm, tải và tổng hợp dữ liệu mẫu Phishing và Benign (hợp lệ) từ các nguồn mở uy tín hoặc thu thập bổ sung theo phạm vi đề tài. | Bộ dữ liệu thô (Raw Dataset) kèm tài liệu mô tả nguồn gốc, ngày thu thập và số lượng mẫu. | Dữ liệu có nguồn gốc rõ ràng, có cả 2 nhãn (Phishing / Legitimate), không vi phạm bản quyền và không đưa tệp dữ liệu quá lớn/rác trái quy định `README.md` lên Git **[Cần xác nhận nguồn & quy mô dữ liệu]**. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **3.1.2** | Làm sạch, chuẩn hóa, gán nhãn và phân chia tập Train/Validation/Test | Loại bỏ bản ghi trùng lặp, URL lỗi định dạng/thiếu giá trị, chuẩn hóa nhãn và chia dữ liệu thành các tập huấn luyện, kiểm định và kiểm thử không rò rỉ dữ liệu (data leakage). | Bộ dữ liệu sạch đã phân chia (Train / Validation / Test) và script tiền xử lý dữ liệu. | Không còn mẫu trùng lặp giữa các tập; tỷ lệ nhãn được kiểm soát và thống kê đầy đủ **[Cần xác nhận tỷ lệ chia và chiến lược cân bằng dữ liệu]**. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **3.2.1** | Trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host) | Xây dựng hàm trích xuất đặc trưng từ chuỗi URL (độ dài URL, số ký tự đặc biệt, ký tự IP, số subdomain, từ khóa đáng ngờ, tuổi tên miền/WHOIS nếu có...). | Mô-đun mã nguồn trích xuất đặc trưng URL và bảng mô tả danh sách đặc trưng (Feature Dictionary). | Chạy ổn định trên toàn bộ tập dữ liệu, không lỗi với các định dạng URL hợp lệ/biến thể và dùng lại được ở pha suy luận (Inference). | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **3.2.2** | Trích xuất đặc trưng nội dung website / HTML / Chứng chỉ SSL | Phân tích và trích xuất đặc trưng từ mã nguồn HTML/DOM (form đăng nhập, liên kết ngoài, thẻ script bất thường) hoặc thông tin chứng chỉ SSL/TLS của website mục tiêu. | Mô-đun mã nguồn trích xuất đặc trưng website và tài liệu mô tả đặc trưng. | Xử lý an toàn các trường hợp website chết/timeout/không phản hồi **[Cần xác nhận từ nhóm có thực hiện phân tích nội dung website trực tiếp hay chỉ tập trung URL]**. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **3.3.1** | Huấn luyện mô hình cơ sở (Baseline) bằng Machine Learning (Scikit-learn) | Xây dựng pipeline huấn luyện các thuật toán ML cơ bản (ví dụ: Logistic Regression, Decision Tree, Random Forest, Gradient Boosting/XGBoost) trên bộ đặc trưng đã trích xuất. | Script huấn luyện baseline và kết quả đo đạc trên tập Validation. | Tái lập được kết quả huấn luyện (có cố định random seed); ghi nhận đầy đủ các chỉ số Accuracy, Precision, Recall, F1-score, ROC-AUC. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **3.3.2** | Thử nghiệm và tinh chỉnh mô hình nâng cao bằng Deep Learning (PyTorch) | Thiết kế/huấn luyện mô hình học sâu (nếu nhóm áp dụng) như mạng nơ-ron xử lý chuỗi ký tự URL hoặc kết hợp đặc trưng bảng, tinh chỉnh siêu tham số (hyperparameter tuning). | Script huấn luyện mô hình PyTorch và log quá trình huấn luyện / tinh chỉnh. | Có so sánh đối chứng rõ ràng với mô hình baseline **[Cần xác nhận từ nhóm về phạm vi áp dụng Deep Learning / PyTorch]**. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **3.3.3** | Đánh giá so sánh các mô hình và đóng gói mô hình tối ưu | Đánh giá toàn diện các mô hình ứng viên trên tập Test độc lập, phân tích ma trận nhầm lẫn (Confusion Matrix), lỗi dương tính giả/âm tính giả và xuất tệp trọng số/pipeline tốt nhất. | Báo cáo đánh giá mô hình và tệp mô hình đã đóng gói (kèm bộ tiền xử lý đồng bộ). | Mô hình được chọn đạt ngưỡng chỉ số mục tiêu đề ra **[Cần xác nhận ngưỡng chỉ số từ tài liệu 01 & 02]**; tải lại và suy luận thành công. | **Dev/AI (Chu Văn Minh)** phối hợp **QA/PMO (Đỗ Mạnh Hùng)** *(Cần xác nhận trong tài liệu 04)* |

---

### 2.4. Nhóm công việc 4.0 — Phát triển và Tích hợp hệ thống phần mềm

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **4.1.1** | Cài đặt môi trường thực thi Python (FastAPI, thư viện AI) và Node.js | Chuẩn hóa phiên bản Python (>= 3.10), danh sách thư viện (`requirements.txt`), và môi trường Node.js (>= 18.x nếu có giao diện web) theo mục 4.1 của `danhsachnhom.md`. | Tệp khai báo phụ thuộc (`requirements.txt`, `package.json` nếu có UI) và hướng dẫn thiết lập môi trường. | Cài đặt mới thành công trên môi trường sạch (Windows 10/11 hoặc Ubuntu 22.04) không lỗi xung đột thư viện **[Cần xác nhận có triển khai mã nguồn hay chỉ dừng ở tài liệu thiết kế]**. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **4.1.2** | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm | Tổ chức thư mục mã nguồn trong phạm vi thư mục `nhom6-66httt2/`, cấu hình loại trừ thư viện/tệp rác (`venv/`, `node_modules/`, `.env`) tuân thủ `.gitignore` và `README.md`. | Cấu trúc thư mục mã nguồn chuẩn trên nhánh `nhom6-66httt2`. | 100% tệp nằm trong `nhom6-66httt2/`; không commit thư mục phụ thuộc, tệp tạm hay khóa bí mật **[Cần xác nhận vị trí đặt mã nguồn: `src/` hay `projects/01-nckh/`]**. | **Dev/AI (Chu Văn Minh)** phối hợp **PM (Nguyễn Đình Đạt)** *(Cần xác nhận trong tài liệu 04)* |
| **4.2.1** | Xây dựng API tiếp nhận URL/website và tiền xử lý dữ liệu đầu vào (FastAPI) | Phát triển các endpoint REST API bằng `FastAPI`, kiểm tra tính hợp lệ của dữ liệu đầu vào (validation), xử lý ngoại lệ và gọi mô-đun trích xuất đặc trưng. | Mã nguồn Backend API (`FastAPI`) cùng tài liệu Swagger/OpenAPI tự động. | API khởi chạy thành công; kiểm tra hợp lệ được URL đầu vào; trả về mã lỗi HTTP chuẩn khi đầu vào sai định dạng. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **4.2.2** | Tích hợp mô hình AI suy luận (Inference) và trả kết quả phân loại | Nạp mô hình AI đã đóng gói ở `3.3.3` vào Backend API, thực hiện suy luận thời gian thực khi nhận yêu cầu và trả về nhãn dự đoán cùng độ tin cậy. | Backend API hoàn chỉnh có khả năng phát hiện URL/website Phishing. | Kết quả trả về từ API khớp với kết quả suy luận trực tiếp của mô hình trên cùng mẫu thử; định dạng JSON đúng đặc tả `2.3.2`. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **4.3.1** | Thiết kế và xây dựng giao diện kiểm tra URL/website (Node.js) | Xây dựng giao diện web tối giản cho người dùng nhập URL cần kiểm tra, hiển thị trạng thái cảnh báo (An toàn / Nghi ngờ / Lừa đảo) và thông tin chi tiết. | Mã nguồn giao diện web (`Frontend` với Node.js >= 18.x). | Giao diện hiển thị rõ ràng, không lỗi bố cục, có kiểm tra đầu vào phía client **[Cần xác nhận từ nhóm trong tài liệu 02 xem có phát triển giao diện web hay không]**. | **Dev/AI (Chu Văn Minh)** *(Hoặc phân công thành viên hỗ trợ — cần xác nhận trong tài liệu 04)* |
| **4.3.2** | Kết nối giao diện người dùng với Backend API | Cấu hình gọi API (CORS, HTTP client), xử lý trạng thái đang tải (loading), hiển thị kết quả trả về từ Backend hoặc thông báo lỗi khi mất kết nối. | Hệ thống Web Prototype hoàn chỉnh (Frontend + Backend + Model). | Gửi URL từ giao diện và nhận đúng kết quả phân tích từ Backend API trong luồng đầu-cuối *(Phụ thuộc xác nhận của gói `4.3.1`)*. | **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |

---

### 2.5. Nhóm công việc 5.0 — Kiểm thử và Đảm bảo chất lượng

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **5.1.1** | Xây dựng kế hoạch kiểm thử tổng thể (Test Plan) | Xác định phạm vi kiểm thử (kiểm thử mô hình AI, kiểm thử API, kiểm thử giao diện nếu có), phương pháp kiểm thử, môi trường và tiêu chuẩn đạt/không đạt. | Tài liệu Kế hoạch kiểm thử (Test Plan). | Bao phủ đầy đủ các thành phần trong phạm vi dự án và thống nhất với tiêu chí nghiệm thu của `02_tuyen_bo_pham_vi.md`. | **QA/PMO (Đỗ Mạnh Hùng)** *(Cần xác nhận trong tài liệu 04)* |
| **5.1.2** | Xây dựng bộ ca kiểm thử (Test Cases) và tập dữ liệu kiểm thử độc lập | Viết các ca kiểm thử chi tiết (URL hợp lệ, URL Phishing thực tế, URL biến thể/rút gọn, URL lỗi định dạng, tải đồng thời) kèm kết quả mong đợi. | Bảng danh sách Test Cases và tập mẫu kiểm thử độc lập. | Đầy đủ cả ca kiểm thử tích cực (Positive), tiêu cực (Negative) và trường hợp biên (Edge cases). | **QA/PMO (Đỗ Mạnh Hùng)** phối hợp **BA (Khuất Duy Sơn)** *(Cần xác nhận trong tài liệu 04)* |
| **5.2.1** | Kiểm thử chức năng API, giao diện và tích hợp đầu-cuối | Thực thi bộ Test Cases trên Backend API (và Web UI nếu triển khai), ghi nhận kết quả thực tế, chụp ảnh/log minh chứng. | Báo cáo kết quả thực thi kiểm thử chức năng (Test Execution Report). | 100% ca kiểm thử mức độ ưu tiên cao (Critical/High) đạt trạng thái Pass; các ca Fail được lập phiếu lỗi đầy đủ. | **QA/PMO (Đỗ Mạnh Hùng)** *(Cần xác nhận trong tài liệu 04)* |
| **5.2.2** | Kiểm thử hiệu năng, độ trễ và độ chính xác mô hình trên mẫu thực tế | Đo thời gian phản hồi trung bình của API khi suy luận và đánh giá lại tỷ lệ nhận diện đúng/nhầm trên tập URL mới ngoài tập huấn luyện. | Báo cáo kiểm thử hiệu năng và độ tin cậy thực tế. | Đáp ứng ngưỡng độ trễ và độ chính xác mục tiêu **[Cần xác nhận ngưỡng đo lường cụ thể từ tài liệu 01 & 02]**. | **QA/PMO (Đỗ Mạnh Hùng)** phối hợp **Dev/AI (Chu Văn Minh)** *(Cần xác nhận trong tài liệu 04)* |
| **5.3.1** | Ghi nhận, khắc phục lỗi (Bug fixing) và kiểm thử hồi quy | Tổng hợp danh sách lỗi phát hiện ở `5.2.1` và `5.2.2`, chỉnh sửa mã nguồn/mô hình và chạy kiểm thử hồi quy (Regression Testing) xác nhận đã sửa triệt để. | Nhật ký theo dõi lỗi (Bug Log) đã đóng và kết quả kiểm thử hồi quy. | Không còn lỗi nghiêm trọng (Blocker/Critical) mở; các chức năng đã ổn định không phát sinh lỗi mới sau khi sửa. | **Dev/AI (Chu Văn Minh)** sửa lỗi; **QA/PMO (Đỗ Mạnh Hùng)** kiểm thử lại *(Cần xác nhận trong tài liệu 04)* |
| **5.3.2** | Đối chiếu kết quả thực tế với tiêu chí nghiệm thu phạm vi dự án | So sánh toàn bộ sản phẩm bàn giao và kết quả kiểm thử với bảng tiêu chí nghiệm thu đã cam kết trong `02_tuyen_bo_pham_vi.md`. | Biên bản rà soát / nghiệm thu nội bộ cấp nhóm. | Toàn bộ tiêu chí nghiệm thu trong `02_tuyen_bo_pham_vi.md` được đánh dấu đạt hoặc ghi nhận rõ phạm vi điều chỉnh đã qua quy trình kiểm soát thay đổi ở tài liệu `04`. | **QA/PMO (Đỗ Mạnh Hùng)** phối hợp **BA (Khuất Duy Sơn)** và **PM (Nguyễn Đình Đạt)** *(Cần xác nhận trong tài liệu 04)* |

---

### 2.6. Nhóm công việc 6.0 — Hoàn thiện tài liệu, Bàn giao và Đóng dự án

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **6.1.1** | Tổng hợp báo cáo tổng kết đề tài NCKH / đồ án | Biên tập báo cáo tổng kết đầy đủ: hồ sơ quản lý dự án (`01`–`04`, tiến độ, rủi ro), cơ sở lý thuyết AI, phương pháp thực nghiệm, kết quả đánh giá và hướng phát triển. | Báo cáo tổng kết đồ án (Markdown/PDF theo quy chuẩn học phần). | Nội dung nhất quán giữa các chương và khớp 100% số liệu thực nghiệm, tài liệu phạm vi; đúng định dạng trình bày học phần. | **PM (Nguyễn Đình Đạt)** tổng hợp cùng cả nhóm *(Cần xác nhận trong tài liệu 04)* |
| **6.1.2** | Hoàn thiện hướng dẫn cài đặt và thực thi mã nguồn / demo | Cập nhật Mục 4 trong `nhom6-66httt2/danhsachnhom.md` (hoặc `README.md` của nhóm) với các bước cài đặt môi trường, lệnh khởi chạy API/UI và ví dụ kiểm thử mẫu. | Tài liệu hướng dẫn cài đặt và vận hành hoàn chỉnh. | Thành viên khác (không phải người viết mã) làm theo đúng hướng dẫn có thể cài đặt và chạy demo thành công. | **Dev/AI (Chu Văn Minh)** soạn; **QA/PMO (Đỗ Mạnh Hùng)** kiểm chứng *(Cần xác nhận trong tài liệu 04)* |
| **6.2.1** | Chuẩn bị slide thuyết trình và kịch bản demo sản phẩm | Thiết kế bộ slide bảo vệ đồ án/NCKH tóm tắt bài toán, giải pháp AI, kết quả kiểm thử, công tác quản lý dự án và xây dựng kịch bản demo trực tiếp (hoặc video dự phòng). | Bộ slide thuyết trình và kịch bản/video demo. | Slide súc tích, đúng thời lượng quy định; kịch bản demo kiểm tra được cả URL hợp lệ lẫn URL Phishing trơn tru. | **PM (Nguyễn Đình Đạt)** chủ trì, cả nhóm phối hợp *(Cần xác nhận trong tài liệu 04)* |
| **6.2.2** | Rà soát kho lưu trữ theo checklist học phần và hoàn tất bàn giao cho GVHD | Kiểm tra toàn bộ 7 tiêu chí trong Mục 8 của `README.md` (đúng nhánh `nhom6-66httt2`, không tệp rác `.gitignore`, không đụng thư mục nhóm khác, đầy đủ `danhsachnhom.md` và tài liệu) trước khi mở Pull Request nộp bài. | Nhánh `nhom6-66httt2` sạch sẽ, đồng bộ và Pull Request nộp bài gửi GVHD. | Đạt 7/7 tiêu chí kiểm tra tại Mục 8 `README.md`; được tất cả thành viên xác nhận hoàn tất tỷ lệ đóng góp. | **QA/PMO (Đỗ Mạnh Hùng)** rà soát; **PM (Nguyễn Đình Đạt)** nộp PR *(Cần xác nhận trong tài liệu 04)* |

---

## PHẦN 3: CÁC ĐIỂM THIẾU THÔNG TIN CẦN NHÓM XÁC NHẬN VÀ ĐỒNG BỘ

Để hoàn thiện và đồng bộ 100% giữa bốn tài liệu `01`, `02`, `03`, `04`, nhóm cần thống nhất và xác nhận các nội dung sau:

| STT | Nội dung cần xác nhận | Tài liệu liên quan | Ảnh hưởng trực tiếp đến WBS |
| :---: | :--- | :--- | :--- |
| 1 | **Mục tiêu SMART, ngưỡng chỉ số AI & mốc thời gian dự án** (Accuracy/F1 mục tiêu, độ trễ API, ngày bắt đầu – kết thúc). | `01_tong_quan_va_muc_tieu.md` | Cập nhật tiêu chí nghiệm thu định lượng cho `1.3.1`, `2.2.2`, `3.3.3`, `5.2.2`. |
| 2 | **Hình thức sản phẩm bàn giao cuối cùng & phạm vi In-Scope / Out-of-Scope** (chỉ mô hình + FastAPI, hay có thêm Web UI bằng Node.js, hay Browser Extension). | `02_tuyen_bo_pham_vi.md` | Xác nhận giữ nguyên hoặc điều chỉnh nhánh `4.3` (Web Prototype) và `4.1.1`. |
| 3 | **Phạm vi phân tích dữ liệu Website & thuật toán AI** (chỉ trích xuất đặc trưng URL hay kết hợp crawl/phân tích HTML/DOM/SSL; có dùng Deep Learning `PyTorch` hay chỉ `Scikit-learn`; nguồn tập dữ liệu). | `01_tong_quan_va_muc_tieu.md`, `02_tuyen_bo_pham_vi.md` | Xác nhận phạm vi cụ thể của `3.1.1`, `3.2.2`, `3.3.2`. |
| 4 | **Mức độ triển khai mã nguồn thực tế** (dự án có triển khai đầy đủ phần mềm minh họa hay chỉ thực hiện hồ sơ quản lý dự án và thử nghiệm mô hình). | `danhsachnhom.md`, `02_tuyen_bo_pham_vi.md` | Quyết định phạm vi thực thi thực tế của nhóm công việc `4.0` và `5.0`. |
| 5 | **Phân công ma trận RACI chi tiết cho các gói công việc `1.3` – `6.2`** (xác định rõ ai là `R`, `A`, `C`, `I` cho từng mã WBS cấp 3). | `04_raci_va_kiem_soat_pham_vi.md` | Chuẩn hóa cột *Người / Vai trò phụ trách* trong Phần 2 để khớp 1-1 với tài liệu 04. |
| 6 | **Quy ước vị trí lưu trữ tài liệu giai đoạn sau & mã nguồn** (tiếp tục trong `nhom6-66httt2/projects/01-nckh/...` hay dùng cấu trúc `docs/` và `src/` như gợi ý trong `README.md`). | `README.md`, `danhsachnhom.md` | Thống nhất đường dẫn Deliverables ở các gói `1.3.1`, `1.3.2`, `4.1.2`, `6.1.1`. |
