# 04. Ma Trận Trách Nhiệm (RACI) Và Quy Trình Kiểm Soát Thay Đổi Phạm Vi

## 1. Thông Tin Chung

- **Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm thực hiện:** `nhom6-66httt2` (Lớp học phần: `QLDACNTT-66HTTT2`)
- **Giảng viên hướng dẫn:** Cuong Do
- **Thành viên phụ trách tài liệu:** Đỗ Mạnh Hùng (MSV: `2451160785` — Thành viên `QA/PMO`)
- **Phiên bản:** `1.1` *(Đã rà soát và đồng bộ với bản cập nhật mới nhất của tệp `01_`, `02_`, `03_` và thư mục `tai_lieu_nckh_goc/`)*
- **Ghi chú:** Các tham chiếu tiến độ trong tài liệu đã cập nhật theo CR-02 (ngày 0 `01/12/2026`, khung 156 ngày, hạn đề xuất `05/05/2027`); CR-02 đang chờ duyệt, chưa thay thế đường cơ sở hiện hành.
- **Tài liệu tham chiếu đồng bộ:**
  - `nhom6-66httt2/danhsachnhom.md` (Thông tin 4 thành viên, vai trò và phân công nhiệm vụ)
  - `01_tong_quan_va_muc_tieu.md` (Tổng quan, mục tiêu SMART, Stakeholders và 4 mốc trong khung 156 ngày từ `01/12/2026` đến `05/05/2027`)
  - `02_tuyen_bo_pham_vi.md` (Tuyên bố phạm vi dự án: `D1`–`D6`, 4 nhóm tiêu chí nghiệm thu, In-Scope/Out-of-Scope, Giả định & Ràng buộc)
  - `03_wbs_phan_ra_cong_viec.md` (Cây WBS 3 cấp và Từ điển WBS gồm **38 gói công việc cấp 3** từ `1.1.1` đến `6.2.2`)
  - `tai_lieu_nckh_goc/` (`1701.07179v3.pdf`, `2205.07411v1.pdf` — tài liệu tham khảo khoa học đầu vào)

---

## PHẦN 1: MA TRẬN PHÂN CÔNG TRÁCH NHIỆM (RACI MATRIX)

### 1.1. Quy ước ký hiệu và nguyên tắc áp dụng RACI

| Ký hiệu | Thuật ngữ | Định nghĩa trách nhiệm trong dự án `nhom6-66httt2` |
| :---: | :--- | :--- |
| **R** | **Responsible** *(Người thực hiện)* | Thành viên trực tiếp thực hiện gói công việc và tạo ra sản phẩm đầu ra (Deliverable). Khi ánh xạ sang GitHub Projects, người giữ vai trò `R` là `Assignee` chính. |
| **A** | **Accountable** *(Người chịu trách nhiệm cuối cùng)* | Người chịu trách nhiệm giải trình cuối cùng về kết quả, kiểm duyệt đối chiếu với tiêu chí nghiệm thu của `02_tuyen_bo_pham_vi.md` và phê duyệt hoàn thành gói công việc. **Mỗi gói công việc cấp 3 chỉ có duy nhất một `A`.** |
| **C** | **Consulted** *(Người được tham vấn)* | Thành viên hoặc bên liên quan cung cấp thông tin chuyên môn, đóng góp ý kiến, thực hiện kiểm tra chéo (peer review) trước khi hoàn thành mốc (giao tiếp hai chiều). |
| **I** | **Informed** *(Người được thông báo)* | Thành viên hoặc bên liên quan được cập nhật tiến độ, kết quả hoặc quyết định sau khi gói công việc hoàn thành (giao tiếp một chiều). |
| **A/R** | **Accountable & Responsible** | Thành viên vừa trực tiếp thực hiện vừa chịu trách nhiệm phê duyệt cuối cùng đối với gói công việc quản trị/tổng hợp (có ít nhất một vai trò `C` kiểm tra chéo). |

**Các vai trò tham gia trong ma trận (đồng bộ `danhsachnhom.md` và Mục 5 tệp `01_`):**

| Viết tắt | Vai trò dự án | Họ và tên | Mã sinh viên | Phạm vi phụ trách trọng tâm |
| :---: | :--- | :--- | :---: | :--- |
| **PM** | Nhóm trưởng (`PM`) | Nguyễn Đình Đạt | `2451160754` | Điều phối chung, quản lý tiến độ theo 4 mốc trong khung 156 ngày (ngày 0 `01/12/2026`, hạn đề xuất `05/05/2027`), phê duyệt nghiệm thu nội bộ (`A`), báo cáo GVHD 1–2 tuần/lần, tổng hợp báo cáo & trình diễn. |
| **BA** | Thành viên (`BA`) | Khuất Duy Sơn | `2451160822` | Tuyên bố phạm vi (`D1`), khảo sát bài toán từ `tai_lieu_nckh_goc/`, đặc tả yêu cầu chức năng/phi chức năng, hỗ trợ giao diện Web UI (`D5`) và chạy thử độc lập. |
| **Dev/AI** | Thành viên (`Dev/AI`) | Chu Văn Minh | `2451160810` | WBS, trích xuất đặc trưng (`D2`), huấn luyện và so sánh mô hình AI (`D3`), Backend API `FastAPI` (`D4`), sửa lỗi và soạn hướng dẫn cài đặt; tham vấn kỹ thuật cho cả nhóm. |
| **QA/PMO** | Thành viên (`QA/PMO`) | Đỗ Mạnh Hùng | `2451160785` | Ma trận RACI & kiểm soát thay đổi phạm vi (`D1`), quản lý rủi ro, làm sạch dữ liệu, đánh giá mô hình, môi trường và tích hợp đầu-cuối, kịch bản và báo cáo kiểm thử (`D6`), rà soát kho Git theo `README.md`. |
| **GVHD** | Giảng viên hướng dẫn | Cuong Do | — | Tham vấn (`C`) các mốc mục tiêu, phạm vi, lựa chọn mô hình và thay đổi lớn; tiếp nhận báo cáo định kỳ 1–2 tuần/lần và sản phẩm nghiệm thu (`I`). |

---

### 1.2. Ma trận RACI chi tiết cho 38 gói công việc WBS (Cấp 3)

> **Quy tắc đồng bộ:** Toàn bộ **38/38 mã WBS cấp 3 (`1.1.1` → `6.2.2`)** giữ nguyên 1-1 theo `03_wbs_phan_ra_cong_viec.md`, đồng thời ánh xạ sang bộ sản phẩm bàn giao `D1`–`D6` của bản `02_tuyen_bo_pham_vi.md` mới nhất và 4 mốc trong khung 156 ngày của `01_tong_quan_va_muc_tieu.md`. Mỗi dòng có **duy nhất 01 `A`** và **tối thiểu 01 `R`**.

#### Nhóm 1.0 — Khởi tạo và Quản lý dự án (`D1` — Mốc 1: hoàn thành 02/01/2027; quản lý xuyên suốt khung 156 ngày)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp & ánh xạ `D1`–`D6` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1.1.1** | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`) | **A** | **R** | C | C | I | `D1` — 3 thành viên xác nhận thông tin thật & email GitHub |
| **1.1.2** | Hoàn thiện tài liệu Tổng quan và Mục tiêu SMART (`01_tong_quan_va_muc_tieu.md`) | **A/R** | C | C | C | C | `D1` — Đã điền hoàn chỉnh; đồng bộ ngưỡng SMART với `02_` |
| **1.1.3** | Xác định và phân tích các bên liên quan (Stakeholders) | **A/R** | C | I | C | I | `D1` — Đã hoàn thiện 4 nhóm Stakeholders ở Mục 5 tệp `01_` |
| **1.2.1** | Xây dựng và thống nhất Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md`) | **A** | **R** | C | C | C | `D1` — Đã cập nhật `D1`–`D6`, 4 nhóm tiêu chí nghiệm thu & ràng buộc |
| **1.2.2** | Xây dựng Cây WBS và Từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | **A** | C | **R** | C | I | `D1` — Đã đồng bộ mã `D1`–`D6` và ngưỡng theo `02_` |
| **1.2.3** | Xây dựng Ma trận RACI và Quy trình kiểm soát thay đổi phạm vi (`04_raci_va_kiem_soat_pham_vi.md`) | **A** | C | C | **R** | I | `D1` — Ánh xạ đủ 38 mã WBS và kiểm tra mâu thuẫn giữa `01_`–`03_` |
| **1.3.1** | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện | **A/R** | C | C | C | I | Bám sát 4 mốc hoàn thành `02/01/2027`, `21/01/2027`, `15/02/2027`, `10/03/2027` tại Mục 6 tệp `01_`; hạn chót đề xuất `05/05/2027` |
| **1.3.2** | Nhận diện, theo dõi và xử lý rủi ro dự án (dữ liệu, kỹ thuật, tiến độ) | **A** | C | C | **R** | I | Theo dõi rủi ro nguồn dữ liệu mở, giới hạn ngân sách `0 VNĐ` & tiến độ |
| **1.3.3** | Tổ chức họp nhóm định kỳ, kiểm soát thay đổi phạm vi và báo cáo GVHD | **A/R** | I | I | C | I | Họp nhóm hàng tuần, báo cáo GVHD `1–2 tuần/lần`; QA ghi Change Log |

#### Nhóm 2.0 — Khảo sát, Phân tích yêu cầu và Thiết kế hệ thống (`D1` — Mốc 1: hoàn thành 02/01/2027)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp & ánh xạ `D1`–`D6` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **2.1.1** | Khảo sát bài toán tấn công Phishing và hạn chế các phương pháp hiện có | **A** | **R** | C | I | C | Tham khảo 2 bài báo trong `tai_lieu_nckh_goc/` (`1701.07179v3`, `2205.07411v1`) |
| **2.1.2** | Nghiên cứu, lựa chọn thuật toán AI phù hợp (`Scikit-learn` / `PyTorch`) | **A/R** | C | C | I | C | So sánh Random Forest, XGBoost, LightGBM hoặc Neural Network (`D3`) |
| **2.2.1** | Đặc tả yêu cầu chức năng (kiểm tra URL, xử lý đầu vào, fallback khi web không truy cập được) | **A** | **R** | C | C | I | Bao phủ kiểm tra URL đơn lẻ/danh sách ngắn, Risk Score `0–100%`, cảnh báo |
| **2.2.2** | Xác định yêu cầu phi chức năng, ngưỡng đánh giá đề xuất và ràng buộc an toàn/quyền riêng tư | **A** | **R** | C | C | C | Chốt thống nhất ngưỡng giữa `01_` & `02_`; tôn trọng `robots.txt`, không thu thập PII |
| **2.3.1** | Thiết kế kiến trúc tổng thể (Tiền xử lý, Mô hình AI, Thành phần xử lý/`FastAPI`, Giao diện/CLI) | **A** | **R** | C | C | I | Kiến trúc đồng bộ `D2` → `D3` → `D4` (`FastAPI`) → `D5` (`Web UI`) |
| **2.3.2** | Thiết kế luồng xử lý dữ liệu, định dạng kết quả dự đoán và cơ chế xử lý lỗi truy cập | **A** | C | C | **R** | I | Chuẩn hóa đầu ra: nhãn phân loại, xác suất tin cậy, chỉ dấu giải thích & timeout |

#### Nhóm 3.0 — Dữ liệu và Xây dựng mô hình AI (`D2`, `D3` — Mốc 2: hoàn thành 21/01/2027)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp & ánh xạ `D1`–`D6` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **3.1.1** | Tìm kiếm, lựa chọn và thu thập tập dữ liệu URL/website có nhãn `Phishing` và `Legitimate` | **A** | **R** | C | C | I | `D2` — Nguồn mở PhishTank, OpenPhish, Tranco/Alexa, Kaggle (`≥ 10.000` mẫu) |
| **3.1.2** | Kiểm tra, làm sạch, xử lý trùng lặp/mất cân bằng và tách tập huấn luyện – kiểm thử độc lập | **A** | I | C | **R** | I | `D2` — Xuất CSV/Parquet sạch, cân bằng nhãn, QA kiểm chứng tách tập độc lập |
| **3.2.1** | Xây dựng bộ trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host) | **A** | C | **R** | I | I | `D2` — Trích xuất Lexical, Host/Domain, WHOIS/SSL nhất quán huấn luyện–suy luận |
| **3.2.2** | Xây dựng bộ trích xuất thông tin công khai của website (có giới hạn an toàn, fallback về URL) | **A** | I | **R** | C | I | `D2` — Đọc thụ động HTML, tôn trọng `robots.txt`, giới hạn tần suất & timeout |
| **3.3.1** | Huấn luyện mô hình AI cơ sở với `Scikit-learn` và lưu thông số tái hiện | **A** | I | **R** | I | I | `D3` — Huấn luyện baseline (Random Forest / XGBoost / LightGBM) trên máy/Colab |
| **3.3.2** | Thử nghiệm, so sánh các mô hình/thuật toán bổ sung (`Scikit-learn` mở rộng hoặc `PyTorch`) | **A** | I | **R** | C | C | `D3` — Tinh chỉnh siêu tham số, so sánh mô hình ML/DL công bằng trên cùng tập |
| **3.3.3** | Đánh giá hiệu năng mô hình trên tập kiểm thử độc lập và đóng gói mô hình lựa chọn | **A** | I | C | **R** | I | `D3` — Đóng gói `.pkl`/`.joblib`/`.pt`; đối chiếu Accuracy, F1-Score, FPR ≤ 5% |

#### Nhóm 4.0 — Phát triển và Tích hợp nguyên mẫu hệ thống (`D4`, `D5` — Mốc 3: hoàn thành 15/02/2027)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp & ánh xạ `D1`–`D6` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **4.1.1** | Chuẩn bị môi trường Python (`>= 3.10`), thư viện AI, `FastAPI` và `Node.js` (`>= 18.x` nếu triển khai UI) | **A** | I | C | **R** | I | Chuẩn hóa `requirements.txt`, `package.json` chạy được trên Windows/Ubuntu |
| **4.1.2** | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm `nhom6-66httt2` | **A** | I | C | **R** | I | QA/PM kiểm tra `.gitignore` không đẩy `venv/`, `node_modules/`, `.env` |
| **4.2.1** | Xây dựng chức năng tiếp nhận URL, kiểm tra định dạng đầu vào và trích xuất đặc trưng | **A/R** | C | C | C | I | `D4` — Xử lý URL sai định dạng/rỗng, timeout, trích xuất đặc trưng thời gian thực |
| **4.2.2** | Tích hợp mô hình AI nạp dự đoán và cung cấp API (`FastAPI`) hoặc giao diện gọi mô hình | **A** | I | **R** | C | I | `D4` — RESTful API kèm Swagger UI, trả nhãn + xác suất tin cậy + chỉ dấu cảnh báo |
| **4.3.1** | Xây dựng giao diện web minh họa (`Node.js` nếu triển khai) hoặc kịch bản chạy thử qua API/CLI | **A** | **R** | C | C | I | `D5` — Web UI (HTML/CSS/JS hoặc React/Next.js) hiển thị An toàn/Nguy hiểm/Nghi ngờ |
| **4.3.2** | Tích hợp luồng đầu-cuối (nhập URL, xử lý lỗi truy cập/định dạng, hiển thị kết quả dự đoán) | **A** | C | C | **R** | I | `D4` + `D5` — Kết nối Web UI với FastAPI, đảm bảo phản hồi ≤ 3s (URL) / ≤ 5s (web) |

#### Nhóm 5.0 — Kiểm thử và Đánh giá chất lượng (`D6` — Mốc 4: hoàn thành 10/03/2027)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp & ánh xạ `D1`–`D6` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **5.1.1** | Xây dựng kế hoạch kiểm thử đối chiếu tiêu chí nghiệm thu | **A/R** | C | C | C | I | `D6` — Bám sát 4 nhóm tiêu chí nghiệm thu tại Mục 4 tệp `02_` & Mục 6 tệp `01_` |
| **5.1.2** | Thiết kế bộ kịch bản kiểm thử (`Phishing`, `Legitimate`, URL sai/rỗng, website không truy cập được) | **A** | **R** | C | **R** | I | `D6` — Bổ sung kịch bản trải nghiệm người dùng thử nghiệm (UAT) theo Mục 5 tệp `01_` |
| **5.2.1** | Thực thi kiểm thử chức năng kiểm tra URL, xử lý lỗi đầu vào và lỗi kết nối website | **A/R** | **R** | C | C | I | `D6` — Kiểm tra API, Web UI trên trình duyệt phổ biến, xử lý ngoại lệ & UAT |
| **5.2.2** | Đo thời gian phản hồi, đánh giá chỉ số mô hình (`Accuracy`, `Precision`, `Recall`, `F1`, `Confusion Matrix`) | **A/R** | I | C | C | I | `D6` — Bổ sung đo **False Positive Rate (FPR ≤ 5%)** & thời gian phản hồi API |
| **5.3.1** | Ghi nhận lỗi, khắc phục và kiểm thử lại các kịch bản bị ảnh hưởng | **A** | I | **R** | **R** | I | Dev/AI sửa lỗi mã nguồn; QA/PMO ghi nhận lỗi và kiểm thử hồi quy |
| **5.3.2** | Lập báo cáo kiểm thử – đánh giá và đối chiếu tiêu chí nghiệm thu | **A** | C | C | **R** | I | `D6` — Tổng hợp số liệu thực nghiệm, phản hồi UAT và phân tích hạn chế tồn tại |

#### Nhóm 6.0 — Hoàn thiện tài liệu, Trình diễn và Bàn giao (`D1`, `D6` — Mốc 4: hoàn thành 10/03/2027)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp & ánh xạ `D1`–`D6` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **6.1.1** | Tổng hợp báo cáo tổng kết dự án/NCKH (bao gồm phân tích kết quả và các hạn chế còn tồn tại) | **A/R** | C | C | C | I | `D6` — Tổng hợp hồ sơ QLDACNTT và kết quả thực nghiệm NCKH theo baseline, hoàn thành trước hạn chót đề xuất `05/05/2027` |
| **6.1.2** | Hoàn thiện tài liệu hướng dẫn cài đặt và sử dụng kèm kiểm chứng chạy thử độc lập | **A** | **R** | **R** | C | I | `D6` — Dev/AI soạn hướng dẫn (`Python ≥ 3.10`, `Node.js ≥ 18.x`); BA chạy thử độc lập |
| **6.2.1** | Chuẩn bị slide thuyết trình và kịch bản trình diễn kiểm tra URL từ đầu đến cuối | **A** | **R** | **R** | C | I | Trình diễn trực tiếp Web UI + Swagger UI kèm phương án dự phòng mất mạng |
| **6.2.2** | Rà soát kho lưu trữ nhánh `nhom6-66httt2` theo checklist `README.md` và nộp Pull Request cho GVHD | **A/R** | I | I | **R** | I | QA/PMO kiểm tra 7/7 tiêu chí Mục 8 `README.md`; PM mở PR nộp GVHD Cuong Do |

---

### 1.3. Tổng hợp phân bổ tải trách nhiệm & Nhận xét cân bằng tải

| Thành viên | Vai trò | Số gói giữ `A` | Số gói giữ `R` *(bao gồm `A/R`)* | Số gói giữ `C` | Số gói giữ `I` | Đánh giá sơ bộ tải công việc |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Đình Đạt** | `PM` | 38 | **11** | 0 | 0 | Phê duyệt toàn dự án (`A`), điều phối và báo cáo GVHD (`1.0`), chọn thuật toán (`2.1.2`), tiếp nhận URL (`4.2.1`), kế hoạch và đo kiểm thử (`5.1.1`, `5.2.x`), tổng kết và bàn giao (`6.1.1`, `6.2.2`). |
| **Khuất Duy Sơn** | `BA` | 0 | **12** | 14 | 12 | Phụ trách phạm vi (`1.2.1`), khảo sát, đặc tả và kiến trúc (`2.1.1`, `2.2.x`, `2.3.1`), thu thập dữ liệu (`3.1.1`), Web UI (`4.3.1` — `D5`), tham gia kiểm thử và tài liệu (`5.1.2`, `5.2.1`, `6.1.2`, `6.2.1`). |
| **Chu Văn Minh** | `Dev/AI` | 0 | **9** | 26 | 3 | Phụ trách WBS (`1.2.2`) và phần kỹ thuật lõi: đặc trưng (`3.2.x`), huấn luyện và so sánh mô hình (`3.3.1`, `3.3.2`), API (`4.2.2`), sửa lỗi (`5.3.1`); tham vấn các gói kỹ thuật đã chuyển cho thành viên khác. |
| **Đỗ Mạnh Hùng** | `QA/PMO` | 0 | **12** | 22 | 4 | Phụ trách RACI/CR (`1.2.3`), rủi ro (`1.3.2`), luồng dữ liệu và làm sạch dữ liệu (`2.3.2`, `3.1.2`), đánh giá mô hình (`3.3.3`), môi trường và tích hợp (`4.1.x`, `4.3.2`), báo cáo kiểm thử (`5.3.2`) và rà soát kho Git (`6.2.2`). |
| **Cuong Do** | `GVHD` | 0 | **0** | 6 | 32 | Tham vấn chuyên môn ở các mốc mục tiêu, phạm vi, thuật toán & ngưỡng nghiệm thu; tiếp nhận báo cáo định kỳ 1–2 tuần/lần. |

> [!TIP]
> **Khuyến nghị cân bằng tải trong khung 156 ngày (`01/12/2026`–`05/05/2027`, theo CR-02 đang chờ duyệt):**
> Sau cân bằng tải ở Task 03, số gói `R` của Đạt/Sơn/Minh/Hùng là `11/12/9/12` (gói đồng phụ trách tính cho từng người); Utilization trên tổng quỹ giờ nằm trong khoảng `30,79%–34,40%`. `Dev/AI` (Chu Văn Minh) giữ phần lõi AI và API, vẫn là điểm phụ thuộc chính (SPOF) nên cần kiểm tra chéo:
> 1. `BA` (Sơn) phụ trách `3.1.1` (thu thập dữ liệu & mô tả xuất xứ), `2.3.1` và chủ trì Web UI `D5` (`4.3.1`).
> 2. `QA/PMO` (Hùng) phụ trách `2.3.2`, `3.1.2`, `3.3.3`, `4.1.1`, `4.1.2`, `4.3.2`; Minh tham vấn và Pair Work theo Mục 3.2 tệp `01` của Task 03.
> 3. Khi lập `Estimate` trên GitHub Projects, PM theo dõi chênh lệch tải, giữ nguyên tổng effort và phân công đã thống nhất; không hạ effort để làm đẹp Utilization.

---

## PHẦN 2: QUY TRÌNH KIỂM SOÁT THAY ĐỔI PHẠM VI (SCOPE CHANGE CONTROL)

### 2.1. Đường cơ sở phạm vi (Scope Baseline)

Mọi thay đổi phát sinh trong quá trình thực hiện dự án phải được đối chiếu với **Đường cơ sở phạm vi (Scope Baseline)** gồm:
1. `01_tong_quan_va_muc_tieu.md` — Mục tiêu SMART, khung 156 ngày từ `01/12/2026` đến `05/05/2027` và 4 mốc hoàn thành `02/01/2027`, `21/01/2027`, `15/02/2027`, `10/03/2027` (theo CR-02 đang chờ duyệt) cùng danh sách Stakeholders.
2. `02_tuyen_bo_pham_vi.md` — 6 sản phẩm bàn giao (`D1`–`D6`), 4 nhóm tiêu chí nghiệm thu, 5 mục In-Scope, 5 mục Out-of-Scope, các Giả định và 4 nhóm Ràng buộc (Thời gian, Ngân sách `0 VNĐ`, Nhân lực 4 thành viên, Kỹ thuật & Pháp lý).
3. `03_wbs_phan_ra_cong_viec.md` — 38 gói công việc WBS cấp 3 (`1.1.1`–`6.2.2`) và Từ điển WBS.
4. `04_raci_va_kiem_soat_pham_vi.md` — Ma trận RACI và Quy trình kiểm soát thay đổi này.

> **Nguyên tắc chống trôi phạm vi (Anti-Scope Creep):** Không thành viên nào được tự ý thêm tính năng nằm trong 5 mục **Out-of-Scope** (Mục 5.2 tệp `02_`: Firewall/Proxy cấp doanh nghiệp, ứng dụng di động native iOS/Android, xử lý tấn công ngoài Phishing như Malware/DDoS/SQLi/SMS không chứa URL, hạ tầng Cloud chịu tải triệu request/s, thu thập dữ liệu cá nhân nhạy cảm) hoặc phát sinh chi phí vượt ràng buộc **ngân sách 0 VNĐ** khi chưa có phiếu `CR` được phê duyệt.

---

### 2.2. Các tình huống kích hoạt Yêu cầu thay đổi phạm vi (Change Request — CR)

Một phiếu **Yêu cầu thay đổi phạm vi (`CR-xx`)** bắt buộc phải lập khi xuất hiện bất kỳ trường hợp nào sau đây:
- **Thay đổi sản phẩm bàn giao (`D1`–`D6`) hoặc chức năng:** Thêm/bỏ tính năng (ví dụ: đề xuất phát triển thêm Browser Extension hoàn chỉnh, bổ sung kiểm tra hàng loạt file lớn, hoặc thu hẹp Web UI `D5`).
- **Thay đổi ngưỡng tiêu chí nghiệm thu:** Điều chỉnh các chỉ số đánh giá dữ liệu/mô hình/hiệu năng (kích thước tập dữ liệu, `Accuracy`, `F1-Score`, `FPR`, thời gian phản hồi API).
- **Thay đổi công nghệ, nguồn dữ liệu hoặc hạ tầng:** Bổ sung thư viện nặng ngoài khả năng máy cá nhân/Google Colab, thay đổi nguồn dữ liệu công khai hoặc phát sinh yêu cầu dịch vụ/API trả phí.
- **Thay đổi khung tiến độ hoặc phân công RACI:** Thay đổi ngày 0 `01/12/2026`, khung 156 ngày, hạn chót đề xuất `05/05/2027`, một trong 4 mốc (`02/01/2027`, `21/01/2027`, `15/02/2027`, `10/03/2027`) hoặc điều chuyển vai trò `R`/`A` giữa các thành viên.

---

### 2.3. Phân cấp thay đổi và Thẩm quyền phê duyệt

| Cấp độ thay đổi | Tiêu chí nhận diện | Ví dụ cụ thể trong dự án | Thẩm quyền phê duyệt |
| :--- | :--- | :--- | :--- |
| **Cấp 1 — Thay đổi nhỏ (Minor)** | Không thay đổi mục tiêu SMART, `D1`–`D6`, tiêu chí nghiệm thu, 4 mốc tiến độ chính và không chạm Out-of-Scope. | Tinh chỉnh siêu tham số Random Forest/XGBoost, bổ sung trường giải thích trên Swagger UI, cải thiện bố cục nhỏ trên Web UI. | **PM (Nguyễn Đình Đạt)** phê duyệt sau khi tham vấn người thực hiện (`R`) và `QA/PMO`. |
| **Cấp 2 — Thay đổi trung bình (Moderate)** | Thay đổi chi tiết gói WBS cấp 3, thống nhất lại ngưỡng kỹ thuật giữa các tài liệu nội bộ, thay đổi framework UI/ML trong nhóm mã nguồn mở miễn phí, hoặc tái phân công `R` cân bằng tải. | Thống nhất chọn một bộ ngưỡng duy nhất giữa `01_` và `02_`; chọn React/Next.js hay HTML/CSS/JS cho `D5`; chuyển một phần `3.1.1` cho `BA` hỗ trợ. | **Hội đồng nhóm (4/4 thành viên đồng thuận trong họp tuần, PM ký chốt)**; cập nhật Baseline và thông báo GVHD (`I`) trong kỳ báo cáo 1–2 tuần/lần. |
| **Cấp 3 — Thay đổi lớn (Major)** | Ảnh hưởng mục tiêu SMART, cắt giảm sản phẩm cốt lõi (`D1`–`D6`), đưa hạng mục **Out-of-Scope** (Mục 5.2 tệp `02_`) vào phạm vi, vượt ngân sách `0 VNĐ`, vi phạm ràng buộc pháp lý/an toàn (`robots.txt`/PII) hoặc làm trễ hạn chót dự án. | Đề xuất phát triển thêm ứng dụng di động native, tích hợp quét SMS không chứa URL, mua API thương mại hoặc thay đổi hạn bàn giao cuối kỳ. | **Nhóm thẩm định + Bắt buộc trao đổi và xin chấp thuận của GVHD (`Cuong Do`)**. Mặc định **Từ chối (`out-of-scope`)** nếu vượt nguồn lực hoặc ngân sách `0 VNĐ`. |

---

### 2.4. Quy trình 6 bước kiểm soát thay đổi phạm vi

```mermaid
flowchart TD
    S1["Bước 1: Đề xuất & Ghi nhận CR (CR-xx)<br/>(Thành viên / GVHD điền biểu mẫu CR hoặc tạo Issue CR)"]
    S2["Bước 2: Sàng lọc & Đối chiếu Phạm vi<br/>(QA/PMO & BA kiểm tra Baseline, Out-of-Scope, Ngân sách 0đ)"]
    S3["Bước 3: Đánh giá tác động 4 chiều<br/>(Phạm vi WBS · Tiến độ 156 ngày và 4 mốc · Nhân lực/Kỹ thuật · Pháp lý/An toàn)"]
    S4{"Bước 4: Thẩm định & Phê duyệt<br/>(Cấp 1: PM | Cấp 2: 4 thành viên | Cấp 3: + GVHD)"}
    S5A["Bước 5A: Chấp nhận / Chấp nhận có điều kiện<br/>Cập nhật Baseline (01_–04_), WBS & GitHub Issues/Dates"]
    S5B["Bước 5B: Từ chối / Hoãn sang giai đoạn sau<br/>Gắn nhãn out-of-scope, ghi rõ lý do & đóng CR"]
    S6["Bước 6: Thông báo toàn nhóm & Lưu vết<br/>(Cập nhật Change Log và báo cáo GVHD định kỳ)"]

    S1 --> S2 --> S3 --> S4
    S4 -->|"Phê duyệt"| S5A --> S6
    S4 -->|"Từ chối / Hoãn"| S5B --> S6
```

**Chi tiết thực thi từng bước:**
1. **Bước 1 — Đề xuất & Ghi nhận (`CR-xx`):** Người đề xuất lập phiếu theo biểu mẫu chuẩn tại Mục 2.5 (hoặc mở Issue `[CR-xx]` gắn nhãn `type:change-request` trên GitHub Projects).
2. **Bước 2 — Sàng lọc sơ bộ:** `QA/PMO` (Hùng) phối hợp `BA` (Sơn) kiểm tra tính hợp lệ, đối chiếu với 5 mục Out-of-Scope và 4 nhóm Ràng buộc tại Mục 5.2 & 6.2 tệp `02_` (đặc biệt ràng buộc ngân sách `0 VNĐ` và đọc thụ động tôn trọng `robots.txt`).
3. **Bước 3 — Đánh giá tác động 4 chiều:** `BA`, `Dev/AI` (Minh) và `QA/PMO` đánh giá:
   - *Phạm vi (WBS):* Ảnh hưởng mã WBS nào (`1.1.1`–`6.2.2`), sản phẩm bàn giao (`D1`–`D6`) và tiêu chí nghiệm thu nào?
   - *Tiến độ 156 ngày:* Phát sinh bao nhiêu giờ công? Có ảnh hưởng hạn chót đề xuất `05/05/2027` hoặc các mốc `02/01/2027`, `21/01/2027`, `15/02/2027`, `10/03/2027` không?
   - *Nhân lực & Công nghệ:* Thành viên nào thực hiện? Có làm quá tải `Dev/AI` hoặc phát sinh chi phí ngoài công cụ miễn phí không?
   - *Rủi ro & Pháp lý/An toàn:* Có rủi ro thu thập dữ liệu cá nhân nhạy cảm hoặc quét trái phép máy chủ bên thứ ba không?
4. **Bước 4 — Thẩm định & Ra quyết định:** Thực hiện theo đúng bảng thẩm quyền Mục 2.3 với 1 trong 4 kết luận: **Chấp nhận (`Approved`)**, **Chấp nhận có điều kiện (`Approved with Conditions`)**, **Hoãn (`Deferred`)**, hoặc **Từ chối (`Rejected — Out-of-Scope`)**.
5. **Bước 5 — Cập nhật Baseline hoặc Đóng yêu cầu:**
   - Nếu **Chấp nhận**: Tăng phiên bản tài liệu bị ảnh hưởng (`01_`–`04_`), cập nhật lại WBS/RACI và điều chỉnh Issue/Estimate/Target Date tương ứng trên bảng công việc.
   - Nếu **Từ chối / Hoãn**: Ghi rõ lý do trong phiếu/bình luận Issue, gắn nhãn `out-of-scope` và đóng (`Close as not planned`).
6. **Bước 6 — Thông báo & Lưu vết:** `PM` phổ biến quyết định tới cả 4 thành viên trong buổi họp tuần (hoặc kênh Discord/Zalo nhóm); `QA/PMO` cập nhật **Nhật ký thay đổi phạm vi (Mục 2.6)** và đưa vào báo cáo tiến độ định kỳ 1–2 tuần/lần cho GVHD.

---

### 2.5. Biểu mẫu Phiếu yêu cầu thay đổi phạm vi (Change Request Form)

```markdown
### PHIẾU YÊU CẦU THAY ĐỔI PHẠM VI — [CR-xx]

- **Mã CR:** CR-xx
- **Ngày đề xuất:** DD/MM/YYYY
- **Người đề xuất:** [Họ tên – Vai trò / Hoặc GVHD]
- **Phân loại cấp độ:** [ ] Cấp 1 (Nhỏ)  |  [ ] Cấp 2 (Trung bình)  |  [ ] Cấp 3 (Lớn)

#### 1. Nguồn phát sinh & Mô tả yêu cầu thay đổi
- **Nguồn phát sinh:** [Thành viên nội bộ / Góp ý GVHD / Phát sinh thực nghiệm / Phản hồi UAT]
- **Mô tả chi tiết:** [Nội dung yêu cầu thêm, sửa hoặc loại bỏ]
- **Đối chiếu Out-of-Scope (Mục 5.2 tệp 02):** [Có thuộc 5 mục Out-of-Scope không?]

#### 2. Phân tích tác động (Phạm vi – Tiến độ – Nhân lực – Pháp lý/Rủi ro)
- **Tác động đến Phạm vi (WBS / D1–D6 / Tiêu chí nghiệm thu):** [Liệt kê mã WBS và D1–D6 bị ảnh hưởng]
- **Tác động đến Tiến độ (khung dự án / 4 mốc):** [Ước lượng giờ công phát sinh và ảnh hưởng hạn chót, các mốc]
- **Tác động đến Nhân lực & Ngân sách (0 VNĐ):** [Ai thực hiện? Có phát sinh chi phí/công cụ ngoài không?]
- **Tác động đến Pháp lý, An toàn & Rủi ro:** [Đối chiếu Mục 6.2 tệp 02: robots.txt, không thu thập PII]

#### 3. Đề xuất phương án xử lý
- [Phương án A: Chấp nhận kèm điều chỉnh WBS/Dates | Phương án B: Thu hẹp phạm vi | Phương án C: Từ chối – gắn out-of-scope]

#### 4. Quyết định phê duyệt
- **Kết luận:** [ ] Chấp nhận  |  [ ] Chấp nhận có điều kiện  |  [ ] Hoãn  |  [ ] Từ chối (Out-of-Scope)
- **Người quyết định:** Nguyễn Đình Đạt (PM) [kèm ý kiến GVHD Cuong Do nếu là Cấp 3]
- **Lý do & Hành động cập nhật Baseline:** [Căn cứ quyết định và danh sách tệp cần cập nhật]
- **Ngày quyết định:** DD/MM/YYYY
```

#### Phiếu yêu cầu thay đổi — CR-02: Gia hạn khung thời gian dự án

- **Mã CR:** `CR-02`
- **Ngày đề xuất:** `21/12/2026`
- **Người đề xuất:** Nhóm `nhom6-66httt2` (PM Nguyễn Đình Đạt đề xuất; QA/PMO ghi nhận)
- **Phân loại cấp độ:** Cấp 3 — Thay đổi lớn (Major), vì thay đổi mục tiêu SMART Time-bound và các mốc tiến độ của đường cơ sở.

##### 1. Nguồn phát sinh và mô tả

- **Nguồn phát sinh:** Kết quả phân tích CPM trong TH4.
- **Mô tả:** Đề xuất điều chỉnh thời hạn từ hạn gốc `14/02/2027` (`76` ngày tính từ ngày 0 `01/12/2026`) lên `156` ngày (hạn đề xuất `05/05/2027`), tương ứng thêm `80` ngày so với hạn gốc. Không thay đổi phạm vi, 38 gói WBS, sản phẩm bàn giao `D1`–`D6` hoặc tiêu chí nghiệm thu.
- **Lý do:** CPM TH4 cho thấy đường găng dài `100` ngày, dài hơn hạn gốc `76` ngày, do chuỗi quan hệ phụ thuộc tuần tự và quỹ giờ hữu dụng `12` giờ/người/tuần; vì vậy hạn gốc không phù hợp với lịch baseline.
- **Đối chiếu Out-of-Scope:** Không đưa hạng mục Out-of-Scope vào phạm vi.

##### 2. Phân tích tác động bốn chiều

- **Phạm vi:** Không đổi phạm vi, WBS, sản phẩm bàn giao hoặc tiêu chí nghiệm thu.
- **Tiến độ:** Đề xuất điều chỉnh từ hạn gốc `76` ngày lên khung `156` ngày (thêm `80` ngày). Đường găng CPM dài `100` ngày, dự kiến kết thúc `10/03/2027`; so với hạn đề xuất `05/05/2027`, dự trữ dự án là `56` ngày. Bốn mốc đề xuất là `02/01/2027`, `21/01/2027`, `15/02/2027` và `10/03/2027`.
- **Nhân lực và ngân sách:** Không đổi tổng effort (`346,00` giờ), phân công và ngân sách `0 VNĐ`. Quỹ khả dụng mới là `267,43` giờ/người; Utilization sau cân bằng tải khoảng `30,79%–34,40%` (khoảng `33,03%–35,58%` nếu tính thêm đào tạo).
- **Pháp lý, an toàn và rủi ro:** Không thay đổi yêu cầu pháp lý/an toàn; tiếp tục tôn trọng `robots.txt` và không thu thập PII.

##### 3. Phương án thay thế đã cân nhắc

- **Phương án:** Giữ hạn gốc `76` ngày, nén tiến độ và thu hẹp Web UI thành demo API/CLI.
- **Lý do không chọn:** Đường găng `100` ngày dài hơn hạn gốc `24` ngày, nên chưa có cơ sở chứng minh nén tiến độ có thể đáp ứng hạn gốc an toàn. Cắt Web UI cũng làm thay đổi sản phẩm `D5`/phạm vi và cần một CR riêng; không tự ý thực hiện trong CR-02.

##### 4. Quyết định và cập nhật đường cơ sở

- **Kết luận:** **Đề xuất — chờ GVHD/nhóm trưởng duyệt**. Chưa xem là thay đổi được phê duyệt và chưa thay thế đường cơ sở hiện hành.
- **Người quyết định:** PM Nguyễn Đình Đạt và GVHD Cuong Do theo thẩm quyền Cấp 3.
- **Ngày quyết định:** Chưa có.
- **Hành động sau khi được duyệt:** Đồng bộ các tài liệu và Project/Milestone bị ảnh hưởng; khi đó mới cập nhật Scope Baseline dự kiến lên `v1.2`.

---

### 2.6. Nhật ký thay đổi phạm vi (Scope Change Log)

| Mã CR | Ngày đề xuất | Người đề xuất | Tóm tắt nội dung thay đổi | Cấp độ | Trạng thái / Quyết định | Ngày chốt | Tài liệu / WBS bị ảnh hưởng |
| :---: | :---: | :--- | :--- | :---: | :--- | :---: | :--- |
| `CR-02` | `21/12/2026` | Nhóm `nhom6-66httt2` (PM đề xuất) | Đề xuất điều chỉnh hạn gốc `76` → `156` ngày, hạn `14/02/2027` → `05/05/2027`; không đổi phạm vi | Cấp 3 — Major | Đề xuất — chờ GVHD/nhóm trưởng duyệt | Chưa có | `01_`–`04_`, Project/Milestone; dự kiến Scope Baseline `v1.2` sau khi được duyệt |
| `CR-03` | `14/12/2026` | Nhóm `nhom6-66httt2` (theo cân bằng tải Task 03) | Đổi người `R` của 16 gói (`1.1.1`, `2.1.2`, `2.3.1`, `2.3.2`, `3.1.1`, `3.1.2`, `3.3.3`, `4.1.1`, `4.1.2`, `4.2.1`, `4.3.2`, `5.1.1`, `5.1.2`, `5.2.1`, `5.2.2`, `6.2.1`) theo Resource Smoothing; không đổi phạm vi, effort và tiêu chí nghiệm thu | Cấp 2 — Moderate | Đã áp dụng ở PERT và Assignee trên GitHub; **4/4 thành viên đã xác nhận** | `28/12/2026` | `04_` Mục 1.2, bảng PERT, Assignee Issue |
| `CR-01` | `12/12/2026` | PM (tình huống mô phỏng, [Issue #4](https://github.com/DinhDat06/project-qldacnttt/issues/4)) | Bổ sung ứng dụng di động native Android/iOS | Cấp 3 — Major | **Từ chối (Rejected — Out-of-Scope)** | `12/12/2026` | Không; giữ nguyên baseline |
| *CR-00* | *12/2026* | *Nhóm `nhom6-66httt2`* | *Thiết lập Đường cơ sở phạm vi ban đầu phiên bản `1.0`–`1.1` (tệp `01_`–`04_`, 38 gói WBS)* | *Baseline* | *Đang rà soát đồng bộ cuối* | *Giai đoạn khởi tạo* | *`01_`, `02_`, `03_`, `04_`* |

*(Các yêu cầu thay đổi phát sinh trong quá trình thực hiện được `QA/PMO` cập nhật nối tiếp tại bảng này).*

---

## PHẦN 3: BÁO CÁO RÀ SOÁT ĐỒNG BỘ (QA/PMO AUDIT) VÀ XÁC NHẬN

### 3.1. Các điểm lệch giữa `01_`, `02_` và `03_` cần chốt đồng bộ trước khi khóa Baseline

Qua rà soát toàn bộ thư mục `01-pham-vi-du-an/` sau đợt cập nhật mới nhất (và đối chiếu tiêu chí `D1` Mục 4 tệp `02_`: *"Không có mâu thuẫn giữa mục tiêu, phạm vi, WBS và phân công RACI"*), `QA/PMO` ghi nhận **4 điểm không đồng nhất**. Cột cuối ghi tình trạng xử lý ngày 28/12/2026:

| STT | Nội dung lệch / cần sửa | Sự khác biệt phát hiện giữa các tệp | Khuyến nghị chuẩn hóa (Cấp 2) | Người xử lý | Tình trạng |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Ngưỡng hiệu năng mô hình & thời gian phản hồi** | • `01_`: `Accuracy ≥ 95%`, `F1 ≥ 0.94`, phản hồi `< 2s` (URL) / `< 5s` (web).<br/>• `02_`: `Accuracy ≥ 92%`, `F1 ≥ 90%`, `FPR ≤ 5%`, dữ liệu `≥ 10.000` mẫu, phản hồi `≤ 3s` / `≤ 5s`.<br/>• `03_`: vẫn ghi ngưỡng dự thảo cũ `F1 ≥ 0,80`. | Thống nhất **ngưỡng nghiệm thu bắt buộc** theo `02_` (`Accuracy ≥ 92%`, `F1 ≥ 90%`, `FPR ≤ 5%`, `≤ 3s/5s`) và coi mức `95% / 0.94 / < 2s` ở `01_` là **mục tiêu phấn đấu (stretch goal)**; cập nhật lại trong `03_`. | `PM` (Đạt) + `BA` (Sơn) + `Dev/AI` (Minh) | Nhóm đã chốt theo ngưỡng của `02_` ngày 28/12/2026; đã sửa `01_` và `03_` |
| 2 | **Mã hóa Deliverables & Tiêu chí nghiệm thu** | • `02_` mới dùng **`D1`–`D6`** (chốt `D5` là Web UI, gộp Hướng dẫn vào `D6`) và **4 nhóm tiêu chí nghiệm thu**.<br/>• `03_` vẫn giữ mã cũ **`D01`–`D07`**, `AC01`–`AC09` và ghi *"01 chưa điền, 02 bản dự thảo chờ xác nhận, 04 đang trống"*. | `Dev/AI` rà soát cập nhật Phần 1.3, Phần 2 và Phần 3 của `03_wbs_phan_ra_cong_viec.md` theo đúng mã `D1`–`D6` và trạng thái mới nhất của `01_`, `02_`, `04_`. | `Dev/AI` (Chu Văn Minh) | Đã chuyển `03_` sang mã `D1`–`D6` |
| 3 | **Chi tiết "Extension demo" ở `02_` vs `01_`** | • `02_` Mục 2 có cụm `(Web UI / Extension demo)`, còn `02_` Mục 5.1 chỉ nêu *giao diện Web đơn giản* và `01_` Mục 6 nêu *chưa triển khai Browser Extension quy mô lớn*. | Chốt rõ trong V1.0 chỉ làm **Web UI (`D5`)**; bỏ cụm `Extension demo` khỏi Mục 2 tệp `02_` để tránh hiểu nhầm phạm vi khi chấm điểm. | `BA` (Khuất Duy Sơn) | Đã sửa ngày 21/12/2026 (commit `5842723`) |
| 4 | **Lỗi chính tả ghép dòng ở `01_`** | • Dòng 49 của `01_tong_quan_va_muc_tieu.md` bị dính chữ: `"tệp tin tành công:**"` (thiếu ngắt dòng trước `**Tiêu chí thành công:**`). | Tách dòng và sửa đúng thành `...trong tệp tin.` xuống dòng `**Tiêu chí thành công:**`. | `PM` (Nguyễn Đình Đạt) | Đã sửa |

### 3.2. Bảng xác nhận Ma trận RACI và Quy trình kiểm soát phạm vi

| Vai trò | Họ và tên | Nội dung xác nhận | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Nhóm trưởng (`PM`)** | Nguyễn Đình Đạt | Xác nhận trách nhiệm `A` toàn dự án, các gói `A/R` (`1.1.2`, `1.1.3`, `1.3.1`, `1.3.3`, `2.1.2`, `4.2.1`, `5.1.1`, `5.2.1`, `5.2.2`, `6.1.1`, `6.2.2`), lịch họp tuần/báo cáo GVHD và thẩm quyền phê duyệt CR | Chờ xác nhận |
| **Thành viên (`BA`)** | Khuất Duy Sơn | Xác nhận các gói `R` (`1.1.1`, `1.2.1`, `2.1.1`, `2.2.1`, `2.2.2`, `2.3.1`, `3.1.1`, `4.3.1`, `5.1.2`, `5.2.1`, `6.1.2`, `6.2.1`) và phối hợp CR | Chờ xác nhận |
| **Thành viên (`Dev/AI`)** | Chu Văn Minh | Xác nhận các gói `R` kỹ thuật (`1.2.2`, `3.2.1`, `3.2.2`, `3.3.1`, `3.3.2`, `4.2.2`, `5.3.1`, `6.1.2`, `6.2.1`) và kế hoạch chia tải | Chờ xác nhận |
| **Thành viên (`QA/PMO`)** | Đỗ Mạnh Hùng | Người lập tài liệu; xác nhận các gói `R` (`1.2.3`, `1.3.2`, `2.3.2`, `3.1.2`, `3.3.3`, `4.1.1`, `4.1.2`, `4.3.2`, `5.1.2`, `5.3.1`, `5.3.2`, `6.2.2`) và vận hành Change Log | Đã lập CR-02; chờ PM/GVHD quyết định |
| **Giảng viên hướng dẫn** | Cuong Do | Tham vấn định kỳ 1–2 tuần/lần và phê duyệt đối với các thay đổi phạm vi Cấp 3 (nếu phát sinh) | Chờ xác nhận (nếu cần) |
