# 03. Phân Rã Công Việc (WBS) Và Từ Điển WBS

## 1. Thông Tin Chung

- **Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm thực hiện:** `nhom6-66httt2` (Lớp học phần: `QLDACNTT-66HTTT2`)
- **Giảng viên hướng dẫn:** Cuong Do
- **Thành viên phụ trách tài liệu:** Chu Văn Minh (MSV: `2451160810` — Thành viên `Dev/AI`)
- **Tài liệu tham chiếu:**
  - `README.md` (Quy chuẩn kho lưu trữ, nhánh làm việc và checklist nộp bài)
  - `nhom6-66httt2/danhsachnhom.md` (Danh sách thành viên, vai trò, nhiệm vụ và công nghệ dự kiến)
  - `01_tong_quan_va_muc_tieu.md` (Tổng quan và mục tiêu dự án)
  - `02_tuyen_bo_pham_vi.md` (Tuyên bố phạm vi dự án — Phiên bản `1.0 – Bản dự thảo`)
  - `04_raci_va_kiem_soat_pham_vi.md` (Ma trận RACI và kiểm soát thay đổi phạm vi)

> [!NOTE]
> **Ghi chú đồng bộ tài liệu:** Tài liệu này được cập nhật bám sát **Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md` — bản dự thảo `1.0`)**, bao gồm bộ sản phẩm bàn giao `D01`–`D07`, bộ tiêu chí nghiệm thu `AC01`–`AC09`, phạm vi In-Scope / Out-of-Scope, các giả định và ràng buộc (công nghệ, dữ liệu, thời gian/nguồn lực, an toàn và quyền riêng tư).
> Hiện tại, `01_tong_quan_va_muc_tieu.md` vẫn đang ở dạng khung mẫu (chưa điền), `02_tuyen_bo_pham_vi.md` đang ở trạng thái *Chờ xác nhận* (Mục 10) và `04_raci_va_kiem_soat_pham_vi.md` chưa có nội dung. Các ngưỡng định lượng hoặc lựa chọn kỹ thuật còn ở mức đề xuất được đánh dấu rõ để nhóm thống nhất.

---

## PHẦN 1: CÂY WBS (WORK BREAKDOWN STRUCTURE)

### 1.1. Quy ước đánh mã WBS

- **Cấp 0 (`0.0`):** Toàn bộ dự án (hệ thống nguyên mẫu phục vụ học tập, nghiên cứu và trình diễn).
- **Cấp 1 (`1.0` – `6.0`):** Các nhóm công việc / giai đoạn chính của dự án.
- **Cấp 2 (`X.Y`):** Các hạng mục sản phẩm hoặc nhóm hoạt động thành phần thuộc cấp 1.
- **Cấp 3 (`X.Y.Z`):** Các gói công việc (Work Packages) ở cấp thấp nhất, làm cơ sở cho Từ điển WBS, ước lượng tiến độ và ánh xạ ma trận RACI.

### 1.2. Sơ đồ cây phân rã công việc (3 cấp)

```text
0.0 Hệ thống nguyên mẫu tự động phát hiện URL và website lừa đảo (Phishing) ứng dụng AI
├── 1.0 Khởi tạo và Quản lý dự án
│   ├── 1.1 Khởi tạo dự án và tổ chức nhóm
│   │   ├── 1.1.1 Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (danhsachnhom.md)
│   │   ├── 1.1.2 Hoàn thiện tài liệu Tổng quan và Mục tiêu SMART (01_tong_quan_va_muc_tieu.md)
│   │   └── 1.1.3 Xác định và phân tích các bên liên quan (Stakeholders)
│   ├── 1.2 Hoạch định và Kiểm soát phạm vi dự án
│   │   ├── 1.2.1 Xây dựng và thống nhất Tuyên bố phạm vi dự án (02_tuyen_bo_pham_vi.md)
│   │   ├── 1.2.2 Xây dựng Cây WBS và Từ điển WBS (03_wbs_phan_ra_cong_viec.md)
│   │   └── 1.2.3 Xây dựng Ma trận RACI và Quy trình kiểm soát thay đổi phạm vi (04_raci_va_kiem_soat_pham_vi.md)
│   └── 1.3 Quản lý tiến độ, rủi ro và điều phối thực hiện
│       ├── 1.3.1 Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện
│       ├── 1.3.2 Nhận diện, theo dõi và xử lý rủi ro dự án (dữ liệu, kỹ thuật, tiến độ)
│       └── 1.3.3 Tổ chức họp nhóm định kỳ, kiểm soát thay đổi phạm vi và báo cáo GVHD
│
├── 2.0 Khảo sát, Phân tích yêu cầu và Thiết kế hệ thống
│   ├── 2.1 Khảo sát bài toán và nghiên cứu giải pháp AI (In-Scope 1, 3)
│   │   ├── 2.1.1 Khảo sát bài toán tấn công Phishing và hạn chế các phương pháp hiện có
│   │   └── 2.1.2 Nghiên cứu, lựa chọn thuật toán AI phù hợp (Scikit-learn / PyTorch)
│   ├── 2.2 Phân tích yêu cầu và ràng buộc hệ thống
│   │   ├── 2.2.1 Đặc tả yêu cầu chức năng (kiểm tra URL, xử lý đầu vào, fallback khi web không truy cập được)
│   │   └── 2.2.2 Xác định yêu cầu phi chức năng, ngưỡng đánh giá đề xuất và ràng buộc an toàn/quyền riêng tư
│   └── 2.3 Thiết kế kiến trúc nguyên mẫu hệ thống
│       ├── 2.3.1 Thiết kế kiến trúc tổng thể (Tiền xử lý, Mô hình AI, Thành phần xử lý/FastAPI, Giao diện/CLI)
│       └── 2.3.2 Thiết kế luồng xử lý dữ liệu, định dạng kết quả dự đoán và cơ chế xử lý lỗi truy cập
│
├── 3.0 Dữ liệu và Xây dựng mô hình AI (D02, D03)
│   ├── 3.1 Thu thập và Chuẩn bị bộ dữ liệu (In-Scope 2)
│   │   ├── 3.1.1 Tìm kiếm, lựa chọn và thu thập tập dữ liệu URL/website có nhãn Phishing và Legitimate
│   │   └── 3.1.2 Kiểm tra, làm sạch, xử lý trùng lặp/mất cân bằng và tách tập huấn luyện – kiểm thử độc lập
│   ├── 3.2 Phân tích và Trích xuất đặc trưng (In-Scope 3)
│   │   ├── 3.2.1 Xây dựng bộ trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host)
│   │   └── 3.2.2 Xây dựng bộ trích xuất thông tin công khai của website (có giới hạn an toàn, fallback về URL)
│   └── 3.3 Huấn luyện và Đánh giá mô hình AI (In-Scope 4)
│       ├── 3.3.1 Huấn luyện mô hình AI cơ sở với Scikit-learn và lưu thông số tái hiện
│       ├── 3.3.2 Thử nghiệm, so sánh các mô hình/thuật toán bổ sung (Scikit-learn mở rộng hoặc PyTorch)
│       └── 3.3.3 Đánh giá hiệu năng mô hình trên tập kiểm thử độc lập và đóng gói mô hình lựa chọn
│
├── 4.0 Phát triển và Tích hợp nguyên mẫu hệ thống (D04, D05)
│   ├── 4.1 Thiết lập môi trường và cấu trúc mã nguồn
│   │   ├── 4.1.1 Chuẩn bị môi trường Python (>= 3.10), thư viện AI, FastAPI và Node.js (>= 18.x nếu triển khai UI)
│   │   └── 4.1.2 Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm nhom6-66httt2
│   ├── 4.2 Xây dựng Thành phần xử lý và dự đoán (D04 — In-Scope 5)
│   │   ├── 4.2.1 Xây dựng chức năng tiếp nhận URL, kiểm tra định dạng đầu vào và trích xuất đặc trưng
│   │   └── 4.2.2 Tích hợp mô hình AI nạp dự đoán và cung cấp API (FastAPI) hoặc giao diện gọi mô hình
│   └── 4.3 Xây dựng Giao diện minh họa hoặc phương án chạy thử thay thế (D05 — In-Scope 6)
│       ├── 4.3.1 Xây dựng giao diện web minh họa (Node.js nếu triển khai) hoặc kịch bản chạy thử qua API/CLI
│       └── 4.3.2 Tích hợp luồng đầu-cuối (nhập URL, xử lý lỗi truy cập/định dạng, hiển thị kết quả dự đoán)
│
├── 5.0 Kiểm thử và Đánh giá chất lượng (D06)
│   ├── 5.1 Lập kế hoạch và Bộ kịch bản kiểm thử (In-Scope 7)
│   │   ├── 5.1.1 Xây dựng kế hoạch kiểm thử đối chiếu tiêu chí nghiệm thu AC01–AC09
│   │   └── 5.1.2 Thiết kế bộ kịch bản kiểm thử (Phishing, Legitimate, URL sai/rỗng, website không truy cập được)
│   ├── 5.2 Thực thi kiểm thử hệ thống và đánh giá mô hình
│   │   ├── 5.2.1 Thực thi kiểm thử chức năng kiểm tra URL, xử lý lỗi đầu vào và lỗi kết nối website
│   │   └── 5.2.2 Đo thời gian phản hồi, đánh giá chỉ số mô hình (Accuracy, Precision, Recall, F1, Confusion Matrix)
│   └── 5.3 Xử lý lỗi và Nghiệm thu phạm vi
│       ├── 5.3.1 Ghi nhận lỗi, khắc phục và kiểm thử lại các kịch bản bị ảnh hưởng
│       └── 5.3.2 Lập báo cáo kiểm thử – đánh giá (D06) và đối chiếu tiêu chí nghiệm thu AC01–AC09
│
└── 6.0 Hoàn thiện tài liệu, Trình diễn và Bàn giao (D01, D07)
    ├── 6.1 Hoàn thiện tài liệu báo cáo và hướng dẫn sử dụng (In-Scope 8)
    │   ├── 6.1.1 Tổng hợp báo cáo tổng kết dự án/NCKH (bao gồm phân tích kết quả và các hạn chế còn tồn tại)
    │   └── 6.1.2 Hoàn thiện tài liệu hướng dẫn cài đặt và sử dụng (D07) kèm kiểm chứng chạy thử độc lập
    └── 6.2 Trình diễn, Rà soát và Bàn giao dự án
        ├── 6.2.1 Chuẩn bị slide thuyết trình và kịch bản trình diễn kiểm tra URL từ đầu đến cuối (AC09)
        └── 6.2.2 Rà soát kho lưu trữ nhánh nhom6-66httt2 theo checklist README.md và nộp Pull Request cho GVHD
```

### 1.3. Bảng tổng hợp cấu trúc WBS và ánh xạ Tài liệu 02 (`D01`–`D07`, `AC01`–`AC09`)

| Mã WBS | Cấp | Mã cha | Tên hạng mục / Gói công việc | Sản phẩm / Tiêu chí liên quan (Tài liệu 02) | Trạng thái xác nhận |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **0.0** | **0** | — | **Hệ thống nguyên mẫu tự động phát hiện URL và website lừa đảo (Phishing) ứng dụng AI** | `D01`–`D07`, `AC01`–`AC09` | Đã xác định (Bản dự thảo 1.0) |
| **1.0** | **1** | 0.0 | **Khởi tạo và Quản lý dự án** | `D01`, `AC01` | Đã xác định |
| 1.1 | 2 | 1.0 | Khởi tạo dự án và tổ chức nhóm | `D01`, `AC01` | Đã xác định |
| 1.1.1 | 3 | 1.1 | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`) | `D01`, `AC01` | Đã có `danhsachnhom.md` |
| 1.1.2 | 3 | 1.1 | Hoàn thiện tài liệu Tổng quan và Mục tiêu SMART (`01_tong_quan_va_muc_tieu.md`) | `D01`, `AC01` | Chưa điền nội dung ở file `01` |
| 1.1.3 | 3 | 1.1 | Xác định và phân tích các bên liên quan (Stakeholders) | `D01`, `AC01` | Chưa điền đầy đủ ở file `01` |
| 1.2 | 2 | 1.0 | Hoạch định và Kiểm soát phạm vi dự án | `D01`, `AC01` | Đã xác định |
| 1.2.1 | 3 | 1.2 | Xây dựng và thống nhất Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md`) | `D01`, `AC01` | Bản dự thảo 1.0 (chờ xác nhận) |
| 1.2.2 | 3 | 1.2 | Xây dựng Cây WBS và Từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | `D01`, `AC01` | Đang hoàn thiện đồng bộ |
| 1.2.3 | 3 | 1.2 | Xây dựng Ma trận RACI và Quy trình kiểm soát thay đổi phạm vi (`04_raci_va_kiem_soat_pham_vi.md`) | `D01`, `AC01`, Mục 9 (file 02) | File `04` hiện đang trống |
| 1.3 | 2 | 1.0 | Quản lý tiến độ, rủi ro và điều phối thực hiện | Mục 8.3 (file 02) | Đã xác định |
| 1.3.1 | 3 | 1.3 | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện | Mục 8.3 (file 02) | Cần mốc thời gian từ file `01` |
| 1.3.2 | 3 | 1.3 | Nhận diện, theo dõi và xử lý rủi ro dự án (dữ liệu, kỹ thuật, tiến độ) | Mục 7, 8.2 (file 02) | Đã xác định |
| 1.3.3 | 3 | 1.3 | Tổ chức họp nhóm định kỳ, kiểm soát thay đổi phạm vi và báo cáo GVHD | Mục 9 (file 02) | Cần chốt tần suất họp nhóm |
| **2.0** | **1** | 0.0 | **Khảo sát, Phân tích yêu cầu và Thiết kế hệ thống** | `D01`, In-Scope 1, 3 | Đã xác định trong file `02` |
| 2.1 | 2 | 2.0 | Khảo sát bài toán và nghiên cứu giải pháp AI | In-Scope 1, 3 | Đã xác định |
| 2.1.1 | 3 | 2.1 | Khảo sát bài toán tấn công Phishing và hạn chế các phương pháp hiện có | In-Scope 1 | Đã xác định |
| 2.1.2 | 3 | 2.1 | Nghiên cứu, lựa chọn thuật toán AI phù hợp (`Scikit-learn` / `PyTorch`) | In-Scope 4, Mục 8.1 | Cần chốt phương án kỹ thuật |
| 2.2 | 2 | 2.0 | Phân tích yêu cầu và ràng buộc hệ thống | `AC04`–`AC06`, `AC08`, Mục 8.4 | Đã xác định trong file `02` |
| 2.2.1 | 3 | 2.2 | Đặc tả yêu cầu chức năng (kiểm tra URL, xử lý đầu vào, fallback khi web không truy cập được) | `AC04`–`AC06`, `AC08` | Đã xác định trong file `02` |
| 2.2.2 | 3 | 2.2 | Xác định yêu cầu phi chức năng, ngưỡng đánh giá đề xuất và ràng buộc an toàn/quyền riêng tư | Mục 4.1, Mục 8.4 (file 02) | Ngưỡng `F1 >= 0,80`, `<= 5s` chờ chốt |
| 2.3 | 2 | 2.0 | Thiết kế kiến trúc nguyên mẫu hệ thống | `D03`–`D05` | Đã xác định |
| 2.3.1 | 3 | 2.3 | Thiết kế kiến trúc tổng thể (Tiền xử lý, Mô hình AI, Thành phần xử lý/FastAPI, Giao diện/CLI) | `D03`, `D04`, `D05` | Thành phần `D05` chờ nhóm chốt |
| 2.3.2 | 3 | 2.3 | Thiết kế luồng xử lý dữ liệu, định dạng kết quả dự đoán và cơ chế xử lý lỗi truy cập | `AC05`, `AC06`, `AC08` | Đã xác định trong file `02` |
| **3.0** | **1** | 0.0 | **Dữ liệu và Xây dựng mô hình AI** | `D02`, `D03`, `AC02`, `AC03`, `AC07` | Đã xác định trong file `02` |
| 3.1 | 2 | 3.0 | Thu thập và Chuẩn bị bộ dữ liệu | `D02`, `AC02`, In-Scope 2 | Đã xác định |
| 3.1.1 | 3 | 3.1 | Tìm kiếm, lựa chọn và thu thập tập dữ liệu URL/website có nhãn `Phishing` và `Legitimate` | `D02`, `AC02`, Mục 8.2 | Cần chọn nguồn dữ liệu mở cụ thể |
| 3.1.2 | 3 | 3.1 | Kiểm tra, làm sạch, xử lý trùng lặp/mất cân bằng và tách tập huấn luyện – kiểm thử độc lập | `D02`, `AC02`, Mục 8.2 | Đã xác định trong file `02` |
| 3.2 | 2 | 3.0 | Phân tích và Trích xuất đặc trưng | `D02`, `D04`, In-Scope 3 | Đã xác định |
| 3.2.1 | 3 | 3.2 | Xây dựng bộ trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host) | `D04`, In-Scope 3 | Đã xác định |
| 3.2.2 | 3 | 3.2 | Xây dựng bộ trích xuất thông tin công khai của website (có giới hạn an toàn, fallback về URL) | Mục 2, 6, 7, 8.4 (file 02) | Đã xác định giới hạn an toàn |
| 3.3 | 2 | 3.0 | Huấn luyện và Đánh giá mô hình AI | `D03`, `D06`, `AC03`, `AC07` | Đã xác định |
| 3.3.1 | 3 | 3.3 | Huấn luyện mô hình AI cơ sở với `Scikit-learn` và lưu thông số tái hiện | `D03`, `AC03` | Đã xác định |
| 3.3.2 | 3 | 3.3 | Thử nghiệm, so sánh các mô hình/thuật toán bổ sung (`Scikit-learn` mở rộng hoặc `PyTorch`) | `D03`, In-Scope 4 | Cần chốt có dùng `PyTorch` hay không |
| 3.3.3 | 3 | 3.3 | Đánh giá hiệu năng mô hình trên tập kiểm thử độc lập và đóng gói mô hình lựa chọn | `D03`, `D06`, `AC03`, `AC07` | Ngưỡng `F1 >= 0,80` chờ chốt chính thức |
| **4.0** | **1** | 0.0 | **Phát triển và Tích hợp nguyên mẫu hệ thống** | `D04`, `D05`, `AC04`–`AC06` | Đã xác định trong file `02` |
| 4.1 | 2 | 4.0 | Thiết lập môi trường và cấu trúc mã nguồn | Mục 8.1 (file 02), `README.md` | Đã xác định |
| 4.1.1 | 3 | 4.1 | Chuẩn bị môi trường Python (`>= 3.10`), thư viện AI, `FastAPI` và `Node.js` (`>= 18.x` nếu triển khai UI) | Mục 8.1 (file 02), `danhsachnhom.md` | Đã xác định |
| 4.1.2 | 3 | 4.1 | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm `nhom6-66httt2` | `README.md`, `danhsachnhom.md` | Cần thống nhất vị trí `src/` hay `projects/` |
| 4.2 | 2 | 4.0 | Xây dựng Thành phần xử lý và dự đoán | `D04`, `AC04`–`AC06`, `AC08` | Đã xác định |
| 4.2.1 | 3 | 4.2 | Xây dựng chức năng tiếp nhận URL, kiểm tra định dạng đầu vào và trích xuất đặc trưng | `D04`, `AC04`, `AC05`, `AC08` | Đã xác định |
| 4.2.2 | 3 | 4.2 | Tích hợp mô hình AI nạp dự đoán và cung cấp API (`FastAPI`) hoặc giao diện gọi mô hình | `D04`, `AC03`, `AC06` | Cần chốt dùng `FastAPI` hay CLI/module |
| 4.3 | 2 | 4.0 | Xây dựng Giao diện minh họa hoặc phương án chạy thử thay thế | `D05`, In-Scope 6 | Chờ nhóm chốt triển khai `D05` |
| 4.3.1 | 3 | 4.3 | Xây dựng giao diện web minh họa (`Node.js` nếu triển khai) hoặc kịch bản chạy thử qua API/CLI | `D05`, Mục 3 & 8.1 (file 02) | Phụ thuộc quyết định triển khai `D05` |
| 4.3.2 | 3 | 4.3 | Tích hợp luồng đầu-cuối (nhập URL, xử lý lỗi truy cập/định dạng, hiển thị kết quả dự đoán) | `D04`, `D05`, `AC04`–`AC06`, `AC09` | Đã xác định |
| **5.0** | **1** | 0.0 | **Kiểm thử và Đánh giá chất lượng** | `D06`, `AC01`–`AC09` | Đã xác định trong file `02` |
| 5.1 | 2 | 5.0 | Lập kế hoạch và Bộ kịch bản kiểm thử | `D06`, Mục 4.1 (file 02) | Đã xác định |
| 5.1.1 | 3 | 5.1 | Xây dựng kế hoạch kiểm thử đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | `D06`, `AC01`–`AC09` | Đã xác định |
| 5.1.2 | 3 | 5.1 | Thiết kế bộ kịch bản kiểm thử (`Phishing`, `Legitimate`, URL sai/rỗng, website không truy cập được) | `D06`, `AC05`, `AC08`, Mục 4.1 | Đã xác định |
| 5.2 | 2 | 5.0 | Thực thi kiểm thử hệ thống và đánh giá mô hình | `D06`, `AC04`–`AC08` | Đã xác định |
| 5.2.1 | 3 | 5.2 | Thực thi kiểm thử chức năng kiểm tra URL, xử lý lỗi đầu vào và lỗi kết nối website | `D06`, `AC04`–`AC06`, `AC08` | Đã xác định |
| 5.2.2 | 3 | 5.2 | Đo thời gian phản hồi, đánh giá chỉ số mô hình (`Accuracy`, `Precision`, `Recall`, `F1`, `Confusion Matrix`) | `D06`, `AC07`, Mục 4.1 | Ngưỡng `<= 5s`, `F1 >= 0,80` chờ chốt |
| 5.3 | 2 | 5.0 | Xử lý lỗi và Nghiệm thu phạm vi | `D06`, `AC01`–`AC09` | Đã xác định |
| 5.3.1 | 3 | 5.3 | Ghi nhận lỗi, khắc phục và kiểm thử lại các kịch bản bị ảnh hưởng | `D06`, `AC08` | Đã xác định |
| 5.3.2 | 3 | 5.3 | Lập báo cáo kiểm thử – đánh giá (`D06`) và đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | `D06`, `AC01`–`AC09` | Đã xác định |
| **6.0** | **1** | 0.0 | **Hoàn thiện tài liệu, Trình diễn và Bàn giao** | `D01`, `D07`, `AC09` | Đã xác định trong file `02` |
| 6.1 | 2 | 6.0 | Hoàn thiện tài liệu báo cáo và hướng dẫn sử dụng | `D06`, `D07`, In-Scope 8 | Đã xác định |
| 6.1.1 | 3 | 6.1 | Tổng hợp báo cáo tổng kết dự án/NCKH (bao gồm phân tích kết quả và các hạn chế còn tồn tại) | `D01`, `D06`, In-Scope 8 | Đã xác định |
| 6.1.2 | 3 | 6.1 | Hoàn thiện tài liệu hướng dẫn cài đặt và sử dụng (`D07`) kèm kiểm chứng chạy thử độc lập | `D07`, `AC09` | Đã xác định |
| 6.2 | 2 | 6.0 | Trình diễn, Rà soát và Bàn giao dự án | `AC09`, `README.md` | Đã xác định |
| 6.2.1 | 3 | 6.2 | Chuẩn bị slide thuyết trình và kịch bản trình diễn kiểm tra URL từ đầu đến cuối | `AC09`, In-Scope 6, 8 | Đã xác định |
| 6.2.2 | 3 | 6.2 | Rà soát kho lưu trữ nhánh `nhom6-66httt2` theo checklist `README.md` và nộp Pull Request cho GVHD | `AC01`, `AC09`, Mục 8 `README.md` | Đã xác định |

---

## PHẦN 2: TỪ ĐIỂN WBS (WBS DICTIONARY)

Từ điển WBS dưới đây mô tả chi tiết toàn bộ **38 gói công việc cấp 3 (cấp thấp nhất)** từ `1.1.1` đến `6.2.2`, được đối chiếu trực tiếp với danh mục bàn giao `D01`–`D07` và tiêu chí nghiệm thu `AC01`–`AC09` trong `02_tuyen_bo_pham_vi.md`.

> [!IMPORTANT]
> Đối với cột **Người / Vai trò phụ trách**: phân công tài liệu thuộc Nhiệm vụ 01 (`danhsachnhom.md`, `01`, `02`, `03`, `04`) đã xác định chính thức theo `danhsachnhom.md` và Mục 10 của `02_tuyen_bo_pham_vi.md`. Các gói công việc thực thi ở giai đoạn sau được gán theo 4 vai trò (`PM`, `BA`, `Dev/AI`, `QA/PMO`) để thuận tiện ánh xạ vào `04_raci_va_kiem_soat_pham_vi.md` và cần nhóm xác nhận RACI chính thức trong tài liệu 04.

### 2.1. Nhóm công việc 1.0 — Khởi tạo và Quản lý dự án

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1.1.1** | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`) | Tạo nhánh làm việc `nhom6-66httt2`, cấu trúc thư mục nhóm và điền đầy đủ danh sách 4 thành viên, vai trò (`PM`, `BA`, `Dev/AI`, `QA/PMO`), nhiệm vụ, tỷ lệ đóng góp, cấu trúc bàn giao và công nghệ dự kiến. | Nhánh `nhom6-66httt2` và tệp `nhom6-66httt2/danhsachnhom.md` (`D01`). | Đúng cú pháp nhánh/thư mục theo `README.md`; đầy đủ thông tin thành viên và được nhóm thống nhất (`AC01`). | **Nguyễn Đình Đạt** — Nhóm trưởng (PM) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.1.2** | Hoàn thiện tài liệu Tổng quan và Mục tiêu SMART (`01_tong_quan_va_muc_tieu.md`) | Điền hoàn chỉnh bối cảnh, bài toán thực tiễn, mục tiêu theo 5 tiêu chí SMART, mô tả sản phẩm cốt lõi, người dùng mục tiêu, đầu vào/đầu ra, tiêu chí thành công tóm tắt và các mốc thời gian. | Tệp `01_tong_quan_va_muc_tieu.md` hoàn chỉnh (`D01`). | Không còn chỗ trống (`[...]`, `[Điền]`); đồng bộ hoàn toàn với `02_tuyen_bo_pham_vi.md` (`AC01`). | **Nguyễn Đình Đạt** — Nhóm trưởng (PM) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.1.3** | Xác định và phân tích các bên liên quan (Stakeholders) | Xác định mức độ ảnh hưởng và cách phối hợp dự kiến với GVHD (Cuong Do), Nhóm trưởng, Thành viên dự án và Người dùng thử nghiệm/mục tiêu trong Mục 5 của `01_tong_quan_va_muc_tieu.md`. | Bảng phân tích Stakeholders hoàn chỉnh trong `01_tong_quan_va_muc_tieu.md` (`D01`). | Điền đủ 4 nhóm Stakeholders với mức độ ảnh hưởng và cơ chế phối hợp cụ thể (`AC01`). | **Nguyễn Đình Đạt** — Nhóm trưởng (PM) *(Phối hợp các thành viên; xác nhận trong tài liệu 04)* |
| **1.2.1** | Xây dựng và thống nhất Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md`) | Biên soạn `D01`–`D07`, `AC01`–`AC09`, phạm vi In-Scope (8 mục), Out-of-Scope (10 mục), Giả định, Ràng buộc và tổ chức xác nhận bản dự thảo 1.0 với 4 thành viên và GVHD (nếu cần). | Tệp `02_tuyen_bo_pham_vi.md` được phê duyệt/xác nhận (`D01`). | Bao phủ đủ nội dung theo mẫu; bảng xác nhận ở Mục 10 chuyển từ *Chờ xác nhận* sang *Đã xác nhận* (`AC01`). | **Khuất Duy Sơn** — Thành viên (BA) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.2.2** | Xây dựng Cây WBS và Từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | Phân rã toàn bộ phạm vi công việc tối thiểu 3 cấp không trùng lặp, đánh mã WBS chuẩn và lập Từ điển WBS gắn với `D01`–`D07`, `AC01`–`AC09`. | Tệp `03_wbs_phan_ra_cong_viec.md` hoàn chỉnh (`D01`). | Tối thiểu 3 cấp; mã WBS duy nhất; 100% gói cấp thấp nhất có đủ thông tin trong Từ điển WBS và khớp tài liệu `01`, `02`, `04` (`AC01`). | **Chu Văn Minh** — Thành viên (Dev/AI) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.2.3** | Xây dựng Ma trận RACI và Quy trình kiểm soát thay đổi phạm vi (`04_raci_va_kiem_soat_pham_vi.md`) | Ánh xạ các mã WBS với 4 vai trò (`PM`, `BA`, `Dev/AI`, `QA/PMO`) theo RACI và thiết lập quy trình xử lý yêu cầu thay đổi phạm vi theo định hướng Mục 9 của `02_tuyen_bo_pham_vi.md`. | Tệp `04_raci_va_kiem_soat_pham_vi.md` hoàn chỉnh (`D01`). | Mỗi gói WBS cấp 3 có đúng 1 `A` và ít nhất 1 `R`; quy trình kiểm soát thay đổi quy định rõ cách ghi nhận tác động và thẩm quyền phê duyệt (`AC01`). | **Đỗ Mạnh Hùng** — Thành viên (QA/PMO) *(Đã xác định trong `danhsachnhom.md`)* |
| **1.3.1** | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện | Dựa trên cây WBS để ước lượng thời gian, lập lịch trình thực hiện (Gantt/bảng kế hoạch) phù hợp khung thời gian học phần và nguồn lực 4 thành viên (Mục 8.3 tài liệu 02). | Bảng kế hoạch tiến độ dự án *(vị trí lưu theo cấu trúc nhóm)*. | Bao phủ 100% gói công việc WBS; có ngày bắt đầu, kết thúc và mốc kiểm tra **[Cần xác nhận mốc thời gian từ tài liệu `01`]**. | **PM (Nguyễn Đình Đạt)** chủ trì, cả nhóm phối hợp *(Xác nhận trong tài liệu 04)* |
| **1.3.2** | Nhận diện, theo dõi và xử lý rủi ro dự án (dữ liệu, kỹ thuật, tiến độ) | Theo dõi các rủi ro đã nêu trong giả định/ràng buộc tài liệu 02 (dữ liệu mất cân bằng, URL biến đổi theo thời gian, website ngoài không truy cập được, giới hạn tài nguyên) và đề xuất biện pháp ứng phó. | Sổ đăng ký rủi ro (Risk Register). | Mỗi rủi ro có mô tả, mức độ tác động, phương án xử lý và người theo dõi; cập nhật xuyên suốt dự án. | **QA/PMO (Đỗ Mạnh Hùng)** phối hợp **PM (Nguyễn Đình Đạt)** *(Xác nhận trong tài liệu 04)* |
| **1.3.3** | Tổ chức họp nhóm định kỳ, kiểm soát thay đổi phạm vi và báo cáo GVHD | Tổ chức họp rà soát tiến độ, xử lý đề xuất thay đổi phạm vi (nếu phát sinh chức năng/công nghệ/ngưỡng mới theo Mục 9 tài liệu 02) và báo cáo định kỳ với GVHD Cuong Do. | Biên bản họp nhóm, nhật ký thay đổi phạm vi (nếu có) và báo cáo tiến độ. | Ghi nhận đầy đủ các quyết định thống nhất, đặc biệt mọi thay đổi phạm vi đều qua quy trình ở tài liệu `04` **[Cần xác nhận tần suất họp nhóm]**. | **PM (Nguyễn Đình Đạt)** *(Xác nhận trong tài liệu 04)* |

---

### 2.2. Nhóm công việc 2.0 — Khảo sát, Phân tích yêu cầu và Thiết kế hệ thống

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **2.1.1** | Khảo sát bài toán tấn công Phishing và hạn chế các phương pháp hiện có | Nghiên cứu cơ chế giả mạo URL/website lừa đảo, phân tích hạn chế của cách phát hiện truyền thống (như danh sách đen cố định) và tổng hợp tài liệu tham khảo học thuật (In-Scope 1). | Tài liệu khảo sát bài toán và tổng quan nghiên cứu. | Nêu rõ bối cảnh, định nghĩa bài toán `Phishing` vs `Legitimate` và cơ sở khoa học cho hướng tiếp cận AI (`D01`). | **BA (Khuất Duy Sơn)** phối hợp **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **2.1.2** | Nghiên cứu, lựa chọn thuật toán AI phù hợp (`Scikit-learn` / `PyTorch`) | So sánh các hướng thuật toán học máy/học sâu phù hợp với bài toán phân loại URL/website dựa trên ràng buộc phần cứng, dữ liệu miễn phí và thời gian học phần (In-Scope 4, Mục 8.1 & 8.3 tài liệu 02). | Tài liệu phân tích và đề xuất phương án thuật toán AI. | Chỉ rõ mô hình ứng viên, đặc trưng đầu vào cần thiết và lý do lựa chọn phù hợp năng lực nhóm **[Cần chốt có dùng `PyTorch` hay chỉ `Scikit-learn`]**. | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **2.2.1** | Đặc tả yêu cầu chức năng (kiểm tra URL, xử lý đầu vào, fallback khi web không truy cập được) | Mô tả chi tiết các chức năng bắt buộc theo `AC04`–`AC06` và `AC08`: tiếp nhận URL, kiểm tra rỗng/thiếu giao thức/sai định dạng/ký tự lạ, xử lý khi website đích không truy cập được và trả nhãn `Phishing`/`Legitimate`. | Tài liệu đặc tả yêu cầu chức năng (SRS / Use Cases) thuộc `D01`. | Bao phủ đủ `AC04`, `AC05`, `AC06`, `AC08`; loại trừ rõ các hạng mục Out-of-Scope (extension, tự động chặn, vượt CAPTCHA/đăng nhập...). | **BA (Khuất Duy Sơn)** *(Xác nhận trong tài liệu 04)* |
| **2.2.2** | Xác định yêu cầu phi chức năng, ngưỡng đánh giá đề xuất và ràng buộc an toàn/quyền riêng tư | Chốt yêu cầu đo lường (đề xuất Mục 4.1 tài liệu 02: `F1-score >= 0,80`, xử lý `<= 5 giây`), và cụ thể hóa ràng buộc Mục 8.4 (không gửi form, không đăng nhập, không tải tệp gây tác động, ghi chú kết quả chỉ mang tính tham khảo). | Danh mục yêu cầu phi chức năng và quy tắc an toàn hệ thống (`D01`). | Các chỉ số đo lường được thống nhất chính thức với nhóm & GVHD; tích hợp đủ 4 nguyên tắc an toàn/quyền riêng tư của Mục 8.4 tài liệu 02. | **BA (Khuất Duy Sơn)** phối hợp **QA/PMO (Đỗ Mạnh Hùng)** *(Xác nhận trong tài liệu 04)* |
| **2.3.1** | Thiết kế kiến trúc tổng thể (Tiền xử lý, Mô hình AI, Thành phần xử lý/`FastAPI`, Giao diện/CLI) | Thiết kế sơ đồ kiến trúc nguyên mẫu gồm các khối: Tiếp nhận & Kiểm tra đầu vào, Trích xuất đặc trưng, Mô hình AI, Thành phần xử lý/API (`D04`) và Giao diện minh họa (`D05`) hoặc CLI thay thế. | Tài liệu thiết kế kiến trúc hệ thống (sơ đồ Mermaid / Draw.io). | Thể hiện rõ ranh giới từng mô-đun và công nghệ dự kiến theo Mục 8.1 tài liệu 02 **[Cần chốt phương án `D05`]**. | **Dev/AI (Chu Văn Minh)** phối hợp **BA (Khuất Duy Sơn)** *(Xác nhận trong tài liệu 04)* |
| **2.3.2** | Thiết kế luồng xử lý dữ liệu, định dạng kết quả dự đoán và cơ chế xử lý lỗi truy cập | Đặc tả luồng dữ liệu từ URL đầu vào tới kết quả đầu ra JSON/CLI (nhãn `Phishing`/`Legitimate`, điểm tin cậy nếu hỗ trợ, cảnh báo tham khảo, trạng thái fallback nếu không truy cập được website). | Đặc tả luồng xử lý dữ liệu và cấu trúc đầu vào/đầu ra (API/Schema). | Định nghĩa rõ đầu vào hợp lệ, mã/thông báo lỗi cho đầu vào sai (`AC05`) và trạng thái fallback khi web không phản hồi (`AC08`). | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |

---

### 2.3. Nhóm công việc 3.0 — Dữ liệu và Xây dựng mô hình AI (`D02`, `D03`)

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **3.1.1** | Tìm kiếm, lựa chọn và thu thập tập dữ liệu URL/website có nhãn `Phishing` và `Legitimate` | Khảo sát các nguồn dữ liệu mở miễn phí được phép dùng cho học tập (Mục 7.1, 8.2, 8.3 tài liệu 02), tổng hợp dữ liệu gồm cả 2 nhãn `Phishing` và `Legitimate` và ghi chép đầy đủ xuất xứ. | Tập dữ liệu thô và tài liệu mô tả nguồn dữ liệu (`D02`). | Dữ liệu có nhãn phân loại rõ ràng, tuân thủ điều khoản sử dụng nguồn dữ liệu và không phát sinh chi phí trái quy định (`AC02`) **[Cần xác nhận nguồn dữ liệu cụ thể]**. | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **3.1.2** | Kiểm tra, làm sạch, xử lý trùng lặp/mất cân bằng và tách tập huấn luyện – kiểm thử độc lập | Kiểm tra độ tin cậy nhãn, loại bỏ URL trùng lặp/thiếu giá trị, chuẩn hóa định dạng, phân tích mức độ mất cân bằng giữa 2 lớp và tách riêng tập Train/Validation/Test (In-Scope 2, Mục 8.2 tài liệu 02). | Bộ dữ liệu sạch đã phân chia và mã nguồn tiền xử lý (`D02`). | Tập huấn luyện và tập kiểm thử tách biệt hoàn toàn (không rò rỉ dữ liệu); các bước làm sạch và tỷ lệ mất cân bằng được ghi lại đầy đủ (`AC02`). | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **3.2.1** | Xây dựng bộ trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host) | Nghiên cứu và cài đặt các hàm trích xuất đặc trưng từ chuỗi URL (độ dài, ký tự đặc biệt, địa chỉ IP, cấu trúc tên miền/subdomain, từ khóa nghi vấn...) phục vụ cả huấn luyện và suy luận (`D04`, In-Scope 3). | Mô-đun mã nguồn trích xuất đặc trưng URL và danh mục đặc trưng. | Chạy ổn định trên toàn bộ tập dữ liệu `D02`; cho kết quả nhất quán giữa bước huấn luyện và bước dự đoán trực tiếp (`AC03`). | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **3.2.2** | Xây dựng bộ trích xuất thông tin công khai của website (có giới hạn an toàn, fallback về URL) | Cài đặt mô-đun thu thập thông tin công khai an toàn của trang web (chỉ GET/HEAD có timeout ngắn, không đăng nhập, không gửi form, không tải tệp, không vượt CAPTCHA/tường lửa) và tự động fallback về đặc trưng URL khi truy cập thất bại. | Mô-đun trích xuất thông tin website an toàn và cơ chế fallback. | Không làm treo/dừng chương trình khi website không truy cập được (`AC08`); tuân thủ 100% ràng buộc an toàn Mục 8.4 tài liệu 02. | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **3.3.1** | Huấn luyện mô hình AI cơ sở với `Scikit-learn` và lưu thông số tái hiện | Xây dựng pipeline huấn luyện các mô hình học máy cơ sở bằng `Scikit-learn`, cố định tham số ngẫu nhiên và lưu trữ đầy đủ mã nguồn, bộ tiền xử lý cùng siêu tham số để tái hiện kết quả (`D03`). | Mã nguồn huấn luyện baseline, thông số cấu hình và trọng số mô hình (`D03`). | Tái hiện lại được kết quả huấn luyện; mô hình nạp lại và dự đoán được trên dữ liệu đầu vào đúng định dạng (`AC03`). | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **3.3.2** | Thử nghiệm, so sánh các mô hình/thuật toán bổ sung (`Scikit-learn` mở rộng hoặc `PyTorch`) | Thực nghiệm thêm các thuật toán phân loại mạnh hơn hoặc mô hình học sâu bằng `PyTorch` (nếu nhóm lựa chọn theo Mục 8.1 tài liệu 02), tinh chỉnh tham số và đối chiếu với baseline `3.3.1`. | Mã nguồn thử nghiệm và bảng so sánh kết quả thực nghiệm (`D03`). | Có số liệu đối chứng công bằng trên cùng tập dữ liệu kiểm định **[Cần chốt phạm vi có dùng `PyTorch` hay không]**. | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **3.3.3** | Đánh giá hiệu năng mô hình trên tập kiểm thử độc lập và đóng gói mô hình lựa chọn | Đánh giá các mô hình trên tập kiểm thử độc lập với đầy đủ `Accuracy`, `Precision`, `Recall`, `F1-score`, `Confusion Matrix`; phân tích nguyên nhân sai số và đóng gói mô hình tốt nhất để tích hợp (`D03`, `D06`). | Tệp mô hình AI đóng gói (`D03`) và số liệu đánh giá mô hình cho `D06`. | Đầy đủ 4 chỉ số + `Confusion Matrix` và nhận xét trung thực (`AC07`); đối chiếu với ngưỡng mục tiêu đề xuất (`F1 >= 0,80` nếu được nhóm chốt). | **Dev/AI (Chu Văn Minh)** phối hợp **QA/PMO (Đỗ Mạnh Hùng)** *(Xác nhận trong tài liệu 04)* |

---

### 2.4. Nhóm công việc 4.0 — Phát triển và Tích hợp nguyên mẫu hệ thống (`D04`, `D05`)

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **4.1.1** | Chuẩn bị môi trường Python (`>= 3.10`), thư viện AI, `FastAPI` và `Node.js` (`>= 18.x` nếu triển khai UI) | Thiết lập môi trường phát triển trên Windows 10/11 hoặc Ubuntu 22.04, đóng băng danh sách gói phụ thuộc (`requirements.txt`, `package.json` nếu triển khai `D05`) phù hợp Mục 8.1 tài liệu 02. | Tệp cấu hình phụ thuộc (`requirements.txt`, `package.json` nếu có). | Thành viên khác cài đặt được môi trường theo danh sách phụ thuộc mà không xung đột thư viện (`AC09`). | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **4.1.2** | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm `nhom6-66httt2` | Tổ chức thư mục mã nguồn hoàn toàn bên trong `nhom6-66httt2/`, kiểm soát `.gitignore` không đưa `venv/`, `node_modules/`, `.env`, tệp tạm hay tệp nén lớn lên Git theo `README.md`. | Cấu trúc thư mục mã nguồn sạch trên nhánh `nhom6-66httt2`. | 100% mã nguồn nằm trong `nhom6-66httt2/`; không vi phạm quy định tệp cấm của `README.md` **[Cần thống nhất đặt ở `src/` hay `projects/01-nckh/`]**. | **Dev/AI (Chu Văn Minh)** phối hợp **PM (Nguyễn Đình Đạt)** *(Xác nhận trong tài liệu 04)* |
| **4.2.1** | Xây dựng chức năng tiếp nhận URL, kiểm tra định dạng đầu vào và trích xuất đặc trưng | Cài đặt thành phần kiểm tra đầu vào: xử lý chuỗi rỗng, thiếu giao thức, sai cú pháp URL, ký tự không hợp lệ (`AC05`); gọi bộ trích xuất đặc trưng URL/website an toàn kèm cơ chế fallback (`AC08`). | Mô-đun xử lý đầu vào và trích xuất đặc trưng trong `D04`. | Đầu vào hợp lệ đi tiếp tới mô hình (`AC04`); đầu vào sai trả thông báo rõ ràng và không làm dừng chương trình đột ngột (`AC05`). | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **4.2.2** | Tích hợp mô hình AI nạp dự đoán và cung cấp API (`FastAPI`) hoặc giao diện gọi mô hình | Nạp mô hình từ `3.3.3` vào thành phần xử lý (`D04`), xây dựng endpoint `FastAPI` (hoặc hàm/CLI theo phương án nhóm chốt) trả nhãn `Phishing`/`Legitimate`, điểm tin cậy (nếu hỗ trợ) và lưu ý kết quả dự đoán. | Mã nguồn `D04` hoàn chỉnh (kèm tài liệu mô tả API/cách gọi mô hình). | Nạp mô hình và trả đúng định dạng kết quả dự đoán (`AC03`, `AC06`); kết quả ghi rõ là dự đoán mang tính tham khảo của mô hình. | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **4.3.1** | Xây dựng giao diện web minh họa (`Node.js` nếu triển khai) hoặc kịch bản chạy thử qua API/CLI | Nếu nhóm quyết định triển khai `D05`: xây dựng giao diện web đơn giản (`Node.js >= 18.x`) nhập URL và hiển thị kết quả. Nếu không triển khai `D05`: hoàn thiện giao diện dòng lệnh (CLI) hoặc bộ gọi API chuẩn theo lưu ý Mục 3 tài liệu 02. | Mã nguồn Giao diện minh họa (`D05`) hoặc công cụ chạy thử thay thế (API/CLI). | Giao diện/công cụ cho phép người dùng nhập một URL, gửi yêu cầu kiểm tra và đọc được kết quả rõ ràng **[Cần nhóm chốt có làm `D05` hay không]**. | **Dev/AI (Chu Văn Minh)** *(Hoặc phân công thành viên hỗ trợ — xác nhận trong tài liệu 04)* |
| **4.3.2** | Tích hợp luồng đầu-cuối (nhập URL, xử lý lỗi truy cập/định dạng, hiển thị kết quả dự đoán) | Kết nối giao diện/công cụ chạy thử (`4.3.1`) với thành phần xử lý & mô hình AI (`4.2.1`, `4.2.2`), kiểm tra thông suốt từ lúc nhập URL đến khi hiển thị nhãn dự đoán hoặc thông báo lỗi. | Hệ thống nguyên mẫu tích hợp chạy thử được (`D04` + `D05`). | Thực hiện trọn vẹn một lượt kiểm tra URL từ đầu đến cuối trong môi trường thử nghiệm (`AC04`, `AC06`, `AC09`). | **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |

---

### 2.5. Nhóm công việc 5.0 — Kiểm thử và Đánh giá chất lượng (`D06`)

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **5.1.1** | Xây dựng kế hoạch kiểm thử đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | Lập kế hoạch kiểm thử cho toàn bộ nguyên mẫu: phạm vi kiểm thử, môi trường thử nghiệm ổn định, phương pháp kiểm tra cho từng mã `AC01`–`AC09` và ngưỡng đề xuất (Mục 4 & 4.1 tài liệu 02). | Tài liệu Kế hoạch kiểm thử (Test Plan). | Mọi tiêu chí `AC01`–`AC09` đều có cách kiểm tra tương ứng và thống nhất với `02_tuyen_bo_pham_vi.md`. | **QA/PMO (Đỗ Mạnh Hùng)** *(Xác nhận trong tài liệu 04)* |
| **5.1.2** | Thiết kế bộ kịch bản kiểm thử (`Phishing`, `Legitimate`, URL sai/rỗng, website không truy cập được) | Chuẩn bị bộ ca kiểm thử và danh sách URL mẫu thuộc đủ các nhóm: `Phishing`, `Legitimate`, đầu vào rỗng, thiếu giao thức, sai định dạng, ký tự không hợp lệ và website chết/không kết nối được (`AC05`, `AC08`, Mục 4.1 tài liệu 02). | Bảng ca kiểm thử (Test Cases) và tập mẫu kiểm thử độc lập. | Bao phủ đầy đủ trường hợp hợp lệ, sai định dạng và lỗi kết nối website theo yêu cầu kiểm thử ở tài liệu 02 (`AC05`, `AC08`). | **QA/PMO (Đỗ Mạnh Hùng)** phối hợp **BA (Khuất Duy Sơn)** *(Xác nhận trong tài liệu 04)* |
| **5.2.1** | Thực thi kiểm thử chức năng kiểm tra URL, xử lý lỗi đầu vào và lỗi kết nối website | Chạy toàn bộ kịch bản kiểm thử đã thiết kế ở `5.1.2` trên nguyên mẫu tích hợp (`4.3.2`), ghi nhận log/ảnh chụp minh chứng cho từng ca kiểm thử. | Nhật ký thực thi kiểm thử chức năng. | Hệ thống xử lý đúng URL hợp lệ (`AC04`), báo lỗi phù hợp khi đầu vào sai (`AC05`), trả đúng định dạng nhãn (`AC06`) và không treo/dừng bất thường khi website không truy cập được (`AC08`). | **QA/PMO (Đỗ Mạnh Hùng)** *(Xác nhận trong tài liệu 04)* |
| **5.2.2** | Đo thời gian phản hồi, đánh giá chỉ số mô hình (`Accuracy`, `Precision`, `Recall`, `F1`, `Confusion Matrix`) | Thực hiện đo thời gian xử lý trung bình cho một URL trong môi trường ổn định (đối chiếu mục tiêu đề xuất `<= 5 giây`) và tổng hợp số liệu đánh giá mô hình trên tập kiểm thử độc lập (`AC07`). | Bảng số liệu đo thời gian phản hồi và kết quả thực nghiệm mô hình. | Có số liệu đo lường thực tế, trung thực; phân tích rõ nguyên nhân nếu kết quả chưa đạt ngưỡng đề xuất (`AC07`, Mục 4.1 tài liệu 02). | **QA/PMO (Đỗ Mạnh Hùng)** phối hợp **Dev/AI (Chu Văn Minh)** *(Xác nhận trong tài liệu 04)* |
| **5.3.1** | Ghi nhận lỗi, khắc phục và kiểm thử lại các kịch bản bị ảnh hưởng | Lập danh sách các lỗi phát hiện trong quá trình kiểm thử `5.2.1`–`5.2.2`, phối hợp chỉnh sửa mã nguồn/xử lý ngoại lệ và thực hiện kiểm thử lại (re-test/regression). | Nhật ký lỗi (Bug Log) và kết quả kiểm thử lại. | Các lỗi nghiêm trọng (gây treo, crash, sai định dạng đầu ra) được khắc phục và kiểm chứng đạt; các hạn chế còn tồn tại được ghi nhận rõ (`D06`, `AC08`). | **Dev/AI (Chu Văn Minh)** sửa lỗi; **QA/PMO (Đỗ Mạnh Hùng)** kiểm thử lại *(Xác nhận trong tài liệu 04)* |
| **5.3.2** | Lập báo cáo kiểm thử – đánh giá (`D06`) và đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | Biên soạn báo cáo tổng hợp kịch bản kiểm thử, số liệu đánh giá mô hình, nhận xét và các hạn chế còn tồn tại (`D06`); rà soát toàn bộ `AC01`–`AC09`. | Báo cáo kiểm thử và đánh giá mô hình (`D06`) kèm bảng đối chiếu `AC01`–`AC09`. | Có số liệu và nhận xét dựa trên tập kiểm thử độc lập (`AC07`), không chỉ nêu kết luận chung; đủ cơ sở đánh giá nghiệm thu phạm vi. | **QA/PMO (Đỗ Mạnh Hùng)** phối hợp **BA (Khuất Duy Sơn)** và **PM (Nguyễn Đình Đạt)** *(Xác nhận trong tài liệu 04)* |

---

### 2.6. Nhóm công việc 6.0 — Hoàn thiện tài liệu, Trình diễn và Bàn giao (`D01`, `D07`)

| Mã WBS | Tên công việc | Nội dung công việc | Kết quả bàn giao (Deliverables) | Tiêu chí nghiệm thu | Người / Vai trò phụ trách |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **6.1.1** | Tổng hợp báo cáo tổng kết dự án/NCKH (bao gồm phân tích kết quả và các hạn chế còn tồn tại) | Tổng hợp toàn bộ hồ sơ quản lý dự án (`01`–`04`, kế hoạch tiến độ, rủi ro) cùng kết quả kỹ thuật (`D02`–`D06`), phân tích các hạn chế của mô hình và nguyên mẫu theo đúng giới hạn học tập/nghiên cứu. | Báo cáo tổng kết đồ án / NCKH hoàn chỉnh. | Nội dung thống nhất giữa các chương, số liệu khớp 100% với `D06` và phản ánh trung thực phạm vi Out-of-Scope của tài liệu `02`. | **PM (Nguyễn Đình Đạt)** tổng hợp cùng cả nhóm *(Xác nhận trong tài liệu 04)* |
| **6.1.2** | Hoàn thiện tài liệu hướng dẫn cài đặt và sử dụng (`D07`) kèm kiểm chứng chạy thử độc lập | Viết hướng dẫn chi tiết từng bước: chuẩn bị môi trường, cài thư viện, khởi chạy chương trình/API/UI (hoặc CLI thay thế nếu không làm `D05`), thực hiện một lượt kiểm tra URL mẫu và nhờ thành viên khác chạy thử đối chứng. | Tài liệu hướng dẫn cài đặt và sử dụng (`D07` / cập nhật `danhsachnhom.md` Mục 4). | Một thành viên khác trong nhóm (không phải người viết mã) làm theo đúng tài liệu và chạy thử thành công (`AC09`). | **Dev/AI (Chu Văn Minh)** soạn; **Thành viên khác (BA/QA/PM)** chạy thử xác nhận *(Xác nhận trong tài liệu 04)* |
| **6.2.1** | Chuẩn bị slide thuyết trình và kịch bản trình diễn kiểm tra URL từ đầu đến cuối | Thiết kế slide tổng hợp mục tiêu, phạm vi, WBS, phương pháp AI, kết quả đánh giá và chuẩn bị kịch bản demo trực tiếp (kèm phương án dự phòng nếu mạng không truy cập được website bên ngoài). | Bộ slide thuyết trình và kịch bản demo sản phẩm. | Trình diễn thông suốt quy trình từ nhập URL đến nhận kết quả dự đoán trong môi trường đã chuẩn bị (`AC09`). | **PM (Nguyễn Đình Đạt)** chủ trì, cả nhóm phối hợp *(Xác nhận trong tài liệu 04)* |
| **6.2.2** | Rà soát kho lưu trữ nhánh `nhom6-66httt2` theo checklist `README.md` và nộp Pull Request cho GVHD | Kiểm tra 7/7 tiêu chí tại Mục 8 `README.md` (đúng nhánh riêng, đúng đường dẫn `nhom6-66httt2/`, đầy đủ `danhsachnhom.md` và `D01`–`D07`, không tệp rác `.gitignore`, không chạm thư mục nhóm khác) và mở PR nộp bài. | Nhánh `nhom6-66httt2` đạt chuẩn và Pull Request nộp bài gửi GVHD Cuong Do. | Đạt 7/7 tiêu chí Mục 8 `README.md`; hoàn tất xác nhận các tài liệu phạm vi (`AC01`, `AC09`). | **QA/PMO (Đỗ Mạnh Hùng)** rà soát; **PM (Nguyễn Đình Đạt)** nộp PR *(Xác nhận trong tài liệu 04)* |

---

## PHẦN 3: CÁC ĐIỂM CẦN NHÓM XÁC NHẬN VÀ ĐỒNG BỘ TIẾP THEO

So với giai đoạn đầu, tài liệu `02_tuyen_bo_pham_vi.md` (bản dự thảo 1.0) đã làm rõ được bộ bàn giao `D01`–`D07`, tiêu chí nghiệm thu `AC01`–`AC09`, In-Scope/Out-of-Scope và các ràng buộc. Tuy nhiên, vẫn còn các điểm sau cần nhóm thống nhất để khóa phạm vi hoàn chỉnh:

| STT | Nội dung còn thiếu / cần chốt | Nguồn tham chiếu | Ảnh hưởng đến WBS & Từ điển WBS |
| :---: | :--- | :--- | :--- |
| 1 | **Hoàn thiện nội dung `01_tong_quan_va_muc_tieu.md`** (hiện vẫn ở dạng khung mẫu `[...]`, `[Điền]`: mục tiêu SMART, người dùng mục tiêu, mức độ ảnh hưởng Stakeholders và mốc thời gian cụ thể). | `01_tong_quan_va_muc_tieu.md` | Cần có mốc thời gian để hoàn thiện `1.1.2`, `1.1.3` và lập lịch trình tại `1.3.1`. |
| 2 | **Xác nhận chính thức bản dự thảo `02_tuyen_bo_pham_vi.md`** (4 thành viên và GVHD ở Mục 10 đang là *Chờ xác nhận*; đồng thời chỉnh sửa định dạng bảng Markdown nếu cần). | `02_tuyen_bo_pham_vi.md` (Mục 10) | Chốt hiệu lực chính thức cho toàn bộ `D01`–`D07` và `AC01`–`AC09` trong `1.2.1`. |
| 3 | **Chốt ngưỡng kỹ thuật đề xuất** (`F1-score >= 0,80` trên tập kiểm thử độc lập; thời gian phản hồi `<= 5 giây`). | `02_tuyen_bo_pham_vi.md` (Mục 4.1) | Quyết định tiêu chuẩn nghiệm thu chính thức tại `2.2.2`, `3.3.3` và `5.2.2`. |
| 4 | **Chốt phương án triển khai Giao diện minh họa (`D05`) và công nghệ cụ thể** (có làm Giao diện web bằng `Node.js` hay dùng API `FastAPI` / CLI thay thế; chỉ dùng `Scikit-learn` hay thử nghiệm thêm `PyTorch`; chọn nguồn dữ liệu mở nào cho `D02`). | `02_tuyen_bo_pham_vi.md` (Mục 3, 8.1) | Xác định phạm vi thực thi cụ thể của `2.1.2`, `3.1.1`, `3.3.2`, `4.2.2`, `4.3.1`. |
| 5 | **Hoàn thiện `04_raci_va_kiem_soat_pham_vi.md`** (hiện đang trống: phân công `R/A/C/I` cho toàn bộ 38 mã WBS `1.1.1`–`6.2.2` và quy trình phê duyệt thay đổi phạm vi). | `04_raci_va_kiem_soat_pham_vi.md` | Chuẩn hóa cột *Người / Vai trò phụ trách* trong Phần 2 và cơ chế kiểm soát tại `1.2.3`, `1.3.3`. |
| 6 | **Thống nhất vị trí lưu trữ tài liệu giai đoạn sau và mã nguồn** (tiếp tục trong `nhom6-66httt2/projects/01-nckh/...` hay kết hợp `docs/` và `src/` như gợi ý tại `README.md`). | `README.md`, `danhsachnhom.md` | Thống nhất đường dẫn lưu deliverables ở `1.3.1`, `1.3.2`, `4.1.2`, `6.1.1`. |
