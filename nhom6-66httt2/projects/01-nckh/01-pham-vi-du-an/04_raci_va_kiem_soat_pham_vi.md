# 04. Ma Trận Trách Nhiệm (RACI) Và Quy Trình Kiểm Soát Thay Đổi Phạm Vi

## 1. Thông Tin Chung

- **Tên đề tài:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm thực hiện:** `nhom6-66httt2` (Lớp học phần: `QLDACNTT-66HTTT2`)
- **Giảng viên hướng dẫn:** Cuong Do
- **Thành viên phụ trách tài liệu:** Đỗ Mạnh Hùng (MSV: `2451160785` — Thành viên `QA/PMO`)
- **Phiên bản:** `1.0`
- **Tài liệu tham chiếu đồng bộ:**
  - `nhom6-66httt2/danhsachnhom.md` (Danh sách 4 thành viên, vai trò và phân công nhiệm vụ)
  - `01_tong_quan_va_muc_tieu.md` (Tổng quan, mục tiêu SMART và Stakeholders)
  - `02_tuyen_bo_pham_vi.md` (Bản dự thảo `1.0` — `D01`–`D07`, `AC01`–`AC09`, In-Scope/Out-of-Scope, Mục 9)
  - `03_wbs_phan_ra_cong_viec.md` (Cây WBS 3 cấp và Từ điển WBS gồm **38 gói công việc cấp 3** từ `1.1.1` đến `6.2.2`)

---

## PHẦN 1: MA TRẬN PHÂN CÔNG TRÁCH NHIỆM (RACI MATRIX)

### 1.1. Quy ước ký hiệu và nguyên tắc áp dụng RACI

| Ký hiệu | Thuật ngữ | Định nghĩa trách nhiệm trong dự án `nhom6-66httt2` |
| :---: | :--- | :--- |
| **R** | **Responsible** *(Người thực hiện)* | Thành viên trực tiếp thực hiện gói công việc và tạo ra sản phẩm đầu ra (Deliverable). Khi ánh xạ sang công cụ quản lý công việc (như GitHub Issues), người giữ vai trò `R` là người nhận việc (`Assignee`). |
| **A** | **Accountable** *(Người chịu trách nhiệm cuối cùng)* | Người chịu trách nhiệm giải trình cuối cùng về kết quả, kiểm duyệt đối chiếu với tiêu chí nghiệm thu (`AC01`–`AC09`) và phê duyệt hoàn thành gói công việc. **Mỗi gói công việc cấp 3 chỉ có duy nhất một `A`.** |
| **C** | **Consulted** *(Người được tham vấn)* | Thành viên hoặc bên liên quan cung cấp thông tin chuyên môn, đóng góp ý kiến, rà soát chéo trước khi hoàn thiện gói công việc (giao tiếp hai chiều). |
| **I** | **Informed** *(Người được thông báo)* | Thành viên hoặc bên liên quan được cập nhật tiến độ, kết quả hoặc quyết định sau khi gói công việc hoàn thành (giao tiếp một chiều). |
| **A/R** | **Accountable & Responsible** | Thành viên vừa trực tiếp thực hiện vừa chịu trách nhiệm phê duyệt cuối cùng đối với gói công việc đó (áp dụng cho các gói điều phối/quản trị của Nhóm trưởng; vẫn có `C` rà soát chéo). |

**Các vai trò tham gia trong ma trận:**

| Viết tắt | Vai trò dự án | Họ và tên | Mã sinh viên | Phạm vi phụ trách trọng tâm |
| :---: | :--- | :--- | :---: | :--- |
| **PM** | Nhóm trưởng (`PM`) | Nguyễn Đình Đạt | `2451160754` | Điều phối chung, quản lý tiến độ/rủi ro, phê duyệt nghiệm thu nội bộ (`A`), tổng hợp báo cáo & trình diễn. |
| **BA** | Thành viên (`BA`) | Khuất Duy Sơn | `2451160822` | Tuyên bố phạm vi, khảo sát bài toán, đặc tả yêu cầu chức năng/phi chức năng, hỗ trợ giao diện/kịch bản minh họa và chạy thử độc lập. |
| **Dev/AI** | Thành viên (`Dev/AI`) | Chu Văn Minh | `2451160810` | Thiết kế WBS/kiến trúc, dữ liệu `D02`, trích xuất đặc trưng, mô hình AI `D03`, thành phần xử lý/API `D04`, tích hợp và soạn hướng dẫn `D07`. |
| **QA/PMO** | Thành viên (`QA/PMO`) | Đỗ Mạnh Hùng | `2451160785` | Ma trận RACI, kiểm soát thay đổi phạm vi, theo dõi rủi ro, lập kế hoạch & thực thi kiểm thử `D06`, rà soát chất lượng kho Git theo `README.md`. |
| **GVHD** | Giảng viên hướng dẫn | Cuong Do | — | Định hướng chuyên môn, góp ý (`C`) các tài liệu phạm vi/mốc quan trọng, tiếp nhận báo cáo (`I`) và xem xét các thay đổi phạm vi cấp độ lớn. |

---

### 1.2. Ma trận RACI chi tiết cho 38 gói công việc WBS (Cấp 3)

> **Nguyên tắc kiểm chứng chất lượng RACI:** Toàn bộ **38/38 gói công việc cấp 3** (`1.1.1` → `6.2.2`) khớp 1-1 với `03_wbs_phan_ra_cong_viec.md`; mỗi dòng có **duy nhất 01 `A`** và **tối thiểu 01 `R`**.

#### Nhóm 1.0 — Khởi tạo và Quản lý dự án (`D01`, `AC01`)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1.1.1** | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`) | **A/R** | C | C | C | I | 3 thành viên xác nhận thông tin cá nhân & email Git |
| **1.1.2** | Hoàn thiện tài liệu Tổng quan và Mục tiêu SMART (`01_tong_quan_va_muc_tieu.md`) | **A/R** | C | C | C | C | Đồng bộ mốc thời gian & chỉ số SMART với tệp `02` |
| **1.1.3** | Xác định và phân tích các bên liên quan (Stakeholders) | **A/R** | C | I | C | I | Hoàn thiện Mục 5 trong `01_tong_quan_va_muc_tieu.md` |
| **1.2.1** | Xây dựng và thống nhất Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md`) | **A** | **R** | C | C | C | Chốt xác nhận Mục 10 cho bản dự thảo `1.0` |
| **1.2.2** | Xây dựng Cây WBS và Từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | **A** | C | **R** | C | I | Đối chiếu 1-1 với `D01`–`D07` và `AC01`–`AC09` |
| **1.2.3** | Xây dựng Ma trận RACI và Quy trình kiểm soát thay đổi phạm vi (`04_raci_va_kiem_soat_pham_vi.md`) | **A** | C | C | **R** | I | Xác nhận phân công 38 mã WBS và quy trình CR |
| **1.3.1** | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện | **A/R** | C | C | C | I | Dựa trên WBS 3 cấp và mốc thời gian học phần |
| **1.3.2** | Nhận diện, theo dõi và xử lý rủi ro dự án (dữ liệu, kỹ thuật, tiến độ) | **A** | C | C | **R** | I | Theo dõi rủi ro nêu tại Mục 7 & 8.2 tệp `02` |
| **1.3.3** | Tổ chức họp nhóm định kỳ, kiểm soát thay đổi phạm vi và báo cáo GVHD | **A/R** | I | I | C | I | QA/PMO hỗ trợ ghi biên bản & cập nhật Change Log |

#### Nhóm 2.0 — Khảo sát, Phân tích yêu cầu và Thiết kế hệ thống

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **2.1.1** | Khảo sát bài toán tấn công Phishing và hạn chế các phương pháp hiện có | **A** | **R** | C | I | C | Dev/AI tham vấn về khía cạnh kỹ thuật URL/AI |
| **2.1.2** | Nghiên cứu, lựa chọn thuật toán AI phù hợp (`Scikit-learn` / `PyTorch`) | **A** | C | **R** | I | C | Chốt lựa chọn thuật toán phù hợp tài nguyên nhóm |
| **2.2.1** | Đặc tả yêu cầu chức năng (kiểm tra URL, xử lý đầu vào, fallback khi web không truy cập được) | **A** | **R** | C | C | I | Bám sát `AC04`–`AC06`, `AC08` và loại trừ Out-of-Scope |
| **2.2.2** | Xác định yêu cầu phi chức năng, ngưỡng đánh giá đề xuất và ràng buộc an toàn/quyền riêng tư | **A** | **R** | C | C | C | QA/PMO tham vấn ngưỡng `F1 >= 0,80`, `<= 5s` & Mục 8.4 |
| **2.3.1** | Thiết kế kiến trúc tổng thể (Tiền xử lý, Mô hình AI, Thành phần xử lý/`FastAPI`, Giao diện/CLI) | **A** | C | **R** | C | I | Chốt phương án triển khai `D05` cùng cả nhóm |
| **2.3.2** | Thiết kế luồng xử lý dữ liệu, định dạng kết quả dự đoán và cơ chế xử lý lỗi truy cập | **A** | C | **R** | C | I | Đảm bảo đầu ra đáp ứng `AC05`, `AC06`, `AC08` |

#### Nhóm 3.0 — Dữ liệu và Xây dựng mô hình AI (`D02`, `D03`)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **3.1.1** | Tìm kiếm, lựa chọn và thu thập tập dữ liệu URL/website có nhãn `Phishing` và `Legitimate` | **A** | C | **R** | C | I | BA & QA đối chiếu điều khoản sử dụng nguồn dữ liệu mở |
| **3.1.2** | Kiểm tra, làm sạch, xử lý trùng lặp/mất cân bằng và tách tập huấn luyện – kiểm thử độc lập | **A** | I | **R** | C | I | QA kiểm chứng không rò rỉ dữ liệu Train/Test (`AC02`) |
| **3.2.1** | Xây dựng bộ trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host) | **A** | C | **R** | I | I | Đảm bảo nhất quán giữa huấn luyện và dự đoán trực tiếp |
| **3.2.2** | Xây dựng bộ trích xuất thông tin công khai của website (có giới hạn an toàn, fallback về URL) | **A** | I | **R** | C | I | QA rà soát tuân thủ 4 nguyên tắc an toàn Mục 8.4 tệp `02` |
| **3.3.1** | Huấn luyện mô hình AI cơ sở với `Scikit-learn` và lưu thông số tái hiện | **A** | I | **R** | I | I | Cố định seed và lưu pipeline để tái hiện kết quả (`AC03`) |
| **3.3.2** | Thử nghiệm, so sánh các mô hình/thuật toán bổ sung (`Scikit-learn` mở rộng hoặc `PyTorch`) | **A** | I | **R** | C | C | Chỉ dùng `PyTorch` nếu được nhóm chốt phù hợp tài nguyên |
| **3.3.3** | Đánh giá hiệu năng mô hình trên tập kiểm thử độc lập và đóng gói mô hình lựa chọn | **A** | I | **R** | C | I | QA phối hợp đối chứng `Accuracy`, `Precision`, `Recall`, `F1`, `CM` |

#### Nhóm 4.0 — Phát triển và Tích hợp nguyên mẫu hệ thống (`D04`, `D05`)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **4.1.1** | Chuẩn bị môi trường Python (`>= 3.10`), thư viện AI, `FastAPI` và `Node.js` (`>= 18.x` nếu triển khai UI) | **A** | I | **R** | C | I | Đóng băng `requirements.txt` (và `package.json` nếu có) |
| **4.1.2** | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm `nhom6-66httt2` | **A** | I | **R** | C | I | QA/PM kiểm tra `.gitignore` & tuân thủ `README.md` |
| **4.2.1** | Xây dựng chức năng tiếp nhận URL, kiểm tra định dạng đầu vào và trích xuất đặc trưng | **A** | C | **R** | C | I | Kiểm soát đầy đủ ngoại lệ đầu vào theo `AC04`, `AC05`, `AC08` |
| **4.2.2** | Tích hợp mô hình AI nạp dự đoán và cung cấp API (`FastAPI`) hoặc giao diện gọi mô hình | **A** | I | **R** | C | I | Kết quả ghi rõ là dự đoán tham khảo của mô hình (`AC06`) |
| **4.3.1** | Xây dựng giao diện web minh họa (`Node.js` nếu triển khai) hoặc kịch bản chạy thử qua API/CLI | **A** | **R** | C | C | I | BA phụ trách hỗ trợ theo gợi ý tại `03_`; Dev/AI hỗ trợ ghép API |
| **4.3.2** | Tích hợp luồng đầu-cuối (nhập URL, xử lý lỗi truy cập/định dạng, hiển thị kết quả dự đoán) | **A** | C | **R** | C | I | Phối hợp BA (`4.3.1`) và Dev/AI (`4.2.2`) thông luồng đầu-cuối |

#### Nhóm 5.0 — Kiểm thử và Đánh giá chất lượng (`D06`)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **5.1.1** | Xây dựng kế hoạch kiểm thử đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | **A** | C | C | **R** | I | Bao phủ 9 tiêu chí `AC01`–`AC09` của tệp `02` |
| **5.1.2** | Thiết kế bộ kịch bản kiểm thử (`Phishing`, `Legitimate`, URL sai/rỗng, website không truy cập được) | **A** | C | C | **R** | I | BA phối hợp rà soát độ phủ kịch bản theo yêu cầu `2.2.1` |
| **5.2.1** | Thực thi kiểm thử chức năng kiểm tra URL, xử lý lỗi đầu vào và lỗi kết nối website | **A** | I | C | **R** | I | Lưu nhật ký/ảnh chụp minh chứng cho `AC04`–`AC06`, `AC08` |
| **5.2.2** | Đo thời gian phản hồi, đánh giá chỉ số mô hình (`Accuracy`, `Precision`, `Recall`, `F1`, `Confusion Matrix`) | **A** | I | C | **R** | I | Dev/AI phối hợp chạy lại trên tập kiểm thử độc lập (`AC07`) |
| **5.3.1** | Ghi nhận lỗi, khắc phục và kiểm thử lại các kịch bản bị ảnh hưởng | **A** | I | **R** | **R** | I | Dev/AI sửa lỗi mã nguồn; QA/PMO ghi log & kiểm thử hồi quy |
| **5.3.2** | Lập báo cáo kiểm thử – đánh giá (`D06`) và đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | **A** | C | C | **R** | I | Báo cáo trung thực số liệu và hạn chế còn tồn tại (`AC07`) |

#### Nhóm 6.0 — Hoàn thiện tài liệu, Trình diễn và Bàn giao (`D01`, `D07`)

| Mã WBS | Tên gói công việc (Cấp 3) | PM *(Đạt)* | BA *(Sơn)* | Dev/AI *(Minh)* | QA/PMO *(Hùng)* | GVHD *(Cuong Do)* | Ghi chú phối hợp |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **6.1.1** | Tổng hợp báo cáo tổng kết dự án/NCKH (bao gồm phân tích kết quả và các hạn chế còn tồn tại) | **A/R** | C | C | C | I | 3 thành viên cung cấp nội dung phần phụ trách để PM biên tập |
| **6.1.2** | Hoàn thiện tài liệu hướng dẫn cài đặt và sử dụng (`D07`) kèm kiểm chứng chạy thử độc lập | **A** | **R** | **R** | C | I | Dev/AI soạn `D07`; BA chạy thử độc lập xác nhận đạt `AC09` |
| **6.2.1** | Chuẩn bị slide thuyết trình và kịch bản trình diễn kiểm tra URL từ đầu đến cuối | **A/R** | C | C | C | I | Chuẩn bị phương án demo dự phòng khi mất kết nối web ngoài |
| **6.2.2** | Rà soát kho lưu trữ nhánh `nhom6-66httt2` theo checklist `README.md` và nộp Pull Request cho GVHD | **A/R** | I | I | **R** | I | QA/PMO kiểm tra 7/7 tiêu chí `README.md`; PM mở PR nộp GVHD |

---

### 1.3. Tổng hợp phân bổ tải trách nhiệm & Nhận xét cân bằng tải

| Thành viên | Vai trò | Số gói giữ `A` | Số gói giữ `R` *(bao gồm `A/R`)* | Số gói giữ `C` | Số gói giữ `I` | Đánh giá sơ bộ tải công việc |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Đình Đạt** | `PM` | 38 | **8** | 0 | 0 | Chịu trách nhiệm phê duyệt toàn dự án (`A`), trực tiếp thực hiện nhóm quản trị (`1.0`) và tổng kết/bàn giao (`6.0`). |
| **Khuất Duy Sơn** | `BA` | 0 | **6** | 19 | 13 | Phụ trách trọng tâm phạm vi (`1.2.1`), phân tích (`2.0`), hỗ trợ giao diện minh họa (`4.3.1`) và chạy thử độc lập (`6.1.2`). |
| **Chu Văn Minh** | `Dev/AI` | 0 | **18** | 17 | 3 | Đảm nhận khối lượng kỹ thuật lõi lớn nhất (dữ liệu, AI, API/tích hợp tại `3.0` và `4.0`). |
| **Đỗ Mạnh Hùng** | `QA/PMO` | 0 | **9** | 25 | 4 | Phụ trách RACI/CR (`1.2.3`), quản lý rủi ro (`1.3.2`), toàn bộ kiểm thử `5.0` và rà soát chuẩn bàn giao (`6.2.2`). |
| **Cuong Do** | `GVHD` | 0 | **0** | 6 | 32 | Tham vấn chuyên môn ở các mốc mục tiêu, phạm vi, thuật toán & ngưỡng nghiệm thu; nhận báo cáo tiến độ và sản phẩm bàn giao. |

> [!TIP]
> **Khuyến nghị cân bằng tải cho giai đoạn lập tiến độ (`1.3.1`) và triển khai GitHub Projects:**
> Hiện tại vai trò `Dev/AI` (Chu Văn Minh) đảm nhận `18/38` gói `R` (chiếm `47,4%` tổng số gói công việc). Để tránh nút thắt cổ chai ở giai đoạn `3.0` và `4.0`, khi chuyển sang ước lượng thời gian (`Estimate`) và giao việc chi tiết, nhóm trưởng nên:
> 1. Phối hợp để `BA` hỗ trợ thực hiện một phần khảo sát nguồn dữ liệu mở và lập tài liệu mô tả dữ liệu trong `3.1.1`.
> 2. Phối hợp để `QA/PMO` hỗ trợ kiểm tra môi trường cài đặt (`4.1.1`) và chuẩn hóa `.gitignore` / nhánh Git (`4.1.2`).
> 3. Đảm bảo tổng thời lượng thực hiện (`Estimate`) cuối cùng giữa 4 thành viên được phân bổ tương đối cân bằng (chênh lệch không quá `±15–20%`) khi rà soát tải công việc ở giai đoạn thực thi.

---

## PHẦN 2: QUY TRÌNH KIỂM SOÁT THAY ĐỔI PHẠM VI (SCOPE CHANGE CONTROL)

### 2.1. Đường cơ sở phạm vi (Scope Baseline)

Mọi thay đổi phát sinh trong quá trình thực hiện dự án đều được đối chiếu với **Đường cơ sở phạm vi (Scope Baseline)** đã được nhóm thống nhất, bao gồm:
1. **Tài liệu Tổng quan & Mục tiêu SMART:** `01_tong_quan_va_muc_tieu.md`
2. **Tuyên bố phạm vi dự án:** `02_tuyen_bo_pham_vi.md` (7 sản phẩm bàn giao `D01`–`D07`, 9 tiêu chí nghiệm thu `AC01`–`AC09`, 8 hạng mục In-Scope, 10 hạng mục Out-of-Scope, các Giả định và Ràng buộc tại Mục 7–8)
3. **Cây WBS 3 cấp & Từ điển WBS:** `03_wbs_phan_ra_cong_viec.md` (38 gói công việc `1.1.1`–`6.2.2`)
4. **Ma trận RACI & Quy trình kiểm soát thay đổi:** `04_raci_va_kiem_soat_pham_vi.md`

> **Nguyên tắc chống trôi phạm vi (Anti-Scope Creep):** Không thành viên nào được tự ý thêm chức năng mới, thay đổi công nghệ lõi, sử dụng dịch vụ/API trả phí hoặc mở rộng sang 10 hạng mục **Out-of-Scope** (Mục 6 tệp `02_`) khi chưa có Yêu cầu thay đổi (`CR`) được phê duyệt theo đúng thẩm quyền.

---

### 2.2. Các tình huống kích hoạt Yêu cầu thay đổi phạm vi (Change Request — CR)

Theo Mục 9 của `02_tuyen_bo_pham_vi.md`, một **Yêu cầu thay đổi phạm vi (`CR-xx`)** bắt buộc phải được lập khi phát sinh bất kỳ trường hợp nào sau đây:
- **Thay đổi chức năng / sản phẩm bàn giao:** Thêm mới, điều chỉnh hoặc loại bỏ một hạng mục trong `D01`–`D07` (ví dụ: chốt quyết định có triển khai Giao diện web `D05` bằng Node.js hay dùng CLI/API thay thế; hoặc có đề xuất thêm chức năng thuộc Out-of-Scope như tiện ích mở rộng trình duyệt, ứng dụng di động, phân tích vượt CAPTCHA).
- **Thay đổi công nghệ hoặc dữ liệu:** Bổ sung công nghệ ngoài danh mục dự kiến (ví dụ: dùng thêm `PyTorch` bên cạnh `Scikit-learn`, đổi nguồn dữ liệu dẫn tới thay đổi cấu trúc đặc trưng hoặc phát sinh điều khoản bản quyền).
- **Thay đổi tiêu chí nghiệm thu / ngưỡng kỹ thuật:** Điều chỉnh các ngưỡng đo lường (`F1-score`, thời gian phản hồi, phạm vi kịch bản kiểm thử `AC01`–`AC09`).
- **Thay đổi ràng buộc tiến độ / nhân lực:** Điều chỉnh mốc bàn giao lớn hoặc tái phân công trách nhiệm `R/A` giữa các thành viên ảnh hưởng tiến độ chung.

---

### 2.3. Phân cấp thay đổi và Thẩm quyền phê duyệt

| Cấp độ thay đổi | Tiêu chí nhận diện | Ví dụ cụ thể trong dự án | Thẩm quyền phê duyệt |
| :--- | :--- | :--- | :--- |
| **Cấp 1 — Thay đổi nhỏ (Minor)** | Không thay đổi mục tiêu, `D01`–`D07`, `AC01`–`AC09`, không vượt thời gian mốc chính và không chạm Out-of-Scope. | Điều chỉnh siêu tham số mô hình, bổ sung thêm trường log kiểm thử, chỉnh sửa định dạng hiển thị kết quả nhỏ. | **PM (Nguyễn Đình Đạt)** phê duyệt sau khi tham vấn người thực hiện (`R`) và `QA/PMO`. |
| **Cấp 2 — Thay đổi trung bình (Moderate)** | Thay đổi gói công việc WBS cấp 3, lựa chọn phương án công nghệ trong danh mục dự kiến (`D05`, `PyTorch`/`FastAPI`), hoặc tái phân bổ nhân lực nội bộ. | Chốt chuyển `D05` từ Web Node.js sang kịch bản chạy thử FastAPI/CLI; điều chỉnh phân công `R` gói `3.1.1` để cân bằng tải. | **Hội đồng nhóm (4/4 thành viên thống nhất, PM ký chốt quyết định)**; cập nhật tài liệu Baseline tương ứng và thông báo GVHD (`I`). |
| **Cấp 3 — Thay đổi lớn (Major)** | Ảnh hưởng mục tiêu SMART, cắt giảm Deliverable cốt lõi (`D01`–`D04`, `D06`, `D07`), đề xuất đưa hạng mục **Out-of-Scope** vào thực hiện, phát sinh chi phí hoặc trễ hạn học phần. | Đề xuất xây dựng thêm Chrome Extension, mua API trả phí, hoặc bỏ hoàn toàn thành phần kiểm tra URL trực tiếp `D04`. | **Nhóm thẩm định + Bắt buộc trao đổi và có sự chấp thuận của GVHD (`Cuong Do`)** trước khi thực hiện. Mặc định **Từ chối (`out-of-scope`)** nếu vượt nguồn lực học phần. |

---

### 2.4. Quy trình 6 bước kiểm soát thay đổi phạm vi

```mermaid
flowchart TD
    S1["Bước 1: Đề xuất & Ghi nhận CR (CR-xx)<br/>(Thành viên / GVHD điền biểu mẫu CR)"]
    S2["Bước 2: Sàng lọc & Đối chiếu Phạm vi<br/>(QA/PMO & BA kiểm tra Baseline / Out-of-Scope)"]
    S3["Bước 3: Đánh giá tác động 4 chiều<br/>(Phạm vi WBS · Tiến độ · Nhân lực/Kỹ thuật · An toàn Mục 8.4)"]
    S4{"Bước 4: Thẩm định & Phê duyệt<br/>(Cấp 1: PM | Cấp 2: Cả nhóm | Cấp 3: + GVHD)"}
    S5A["Bước 5A: Chấp nhận / Chấp nhận có điều kiện<br/>Cập nhật Baseline (02_, 03_, 04_), WBS & GitHub Issues"]
    S5B["Bước 5B: Từ chối / Hoãn sang giai đoạn sau<br/>Gắn nhãn out-of-scope, ghi rõ lý do & đóng CR"]
    S6["Bước 6: Thông báo nhóm & Lưu vết<br/>(Cập nhật Nhật ký thay đổi Change Log)"]

    S1 --> S2 --> S3 --> S4
    S4 -->|"Phê duyệt"| S5A --> S6
    S4 -->|"Từ chối / Hoãn"| S5B --> S6
```

**Chi tiết thực thi từng bước:**
1. **Bước 1 — Đề xuất & Ghi nhận (`CR-xx`):** Bất kỳ thành viên nào (hoặc theo góp ý của GVHD) khi phát sinh nhu cầu thay đổi phải lập phiếu theo biểu mẫu chuẩn tại Mục 2.5 (hoặc tạo Issue `[CR-xx]` gắn nhãn `type:change-request` khi quản lý trên GitHub Projects).
2. **Bước 2 — Sàng lọc sơ bộ:** `QA/PMO` (Hùng) phối hợp `BA` (Sơn) kiểm tra tính đầy đủ thông tin, xác định xem yêu cầu có trùng lặp hoặc vi phạm 10 điều khoản **Out-of-Scope** và 4 nguyên tắc an toàn **Mục 8.4** của `02_tuyen_bo_pham_vi.md` hay không.
3. **Bước 3 — Đánh giá tác động 4 chiều:** `BA` và `Dev/AI` (Minh) phối hợp `QA/PMO` phân tích định lượng:
   - *Phạm vi (WBS):* Thêm/sửa/xóa gói WBS cấp 3 nào? Ảnh hưởng `D01`–`D07` và `AC01`–`AC09` ra sao?
   - *Tiến độ:* Phát sinh bao nhiêu giờ/ngày công? Có làm chậm mốc bàn giao học phần không?
   - *Nhân lực & Kỹ thuật:* Thành viên nào thực hiện? Có yêu cầu thư viện/phần cứng/chi phí mới không?
   - *Rủi ro & An toàn:* Có phát sinh rủi ro bảo mật, quyền riêng tư hay quá tải cho `Dev/AI` không?
4. **Bước 4 — Xem xét & Ra quyết định:** Thực hiện đúng bảng thẩm quyền Mục 2.3 với 1 trong 4 kết luận: **Chấp nhận (`Approved`)**, **Chấp nhận có điều kiện (`Approved with Conditions`)**, **Hoãn sang phiên bản sau (`Deferred`)**, hoặc **Từ chối (`Rejected — Out-of-Scope`)**.
5. **Bước 5 — Cập nhật Đường cơ sở hoặc Đóng yêu cầu:**
   - Nếu **Chấp nhận**: Cập nhật đồng bộ tệp `02_tuyen_bo_pham_vi.md`, `03_wbs_phan_ra_cong_viec.md`, `04_raci_va_kiem_soat_pham_vi.md` (tăng số phiên bản, ví dụ `1.0 → 1.1`) và tạo/cập nhật gói công việc tương ứng trên bảng quản lý công việc.
   - Nếu **Từ chối / Hoãn**: Ghi rõ căn cứ từ chối (vi phạm Out-of-Scope, vượt thời gian/nguồn lực...), gắn nhãn `out-of-scope` và đóng yêu cầu (`Close as not planned`).
6. **Bước 6 — Thông báo & Lưu vết:** `PM` thông báo kết quả trong nhóm; `QA/PMO` ghi nhận đầy đủ vào **Nhật ký thay đổi phạm vi (Mục 2.6)** làm bằng chứng kiểm soát phạm vi khi báo cáo GVHD.

---

### 2.5. Biểu mẫu Phiếu yêu cầu thay đổi phạm vi (Change Request Form)

```markdown
### PHIẾU YÊU CẦU THAY ĐỔI PHẠM VI — [CR-xx]

- **Mã CR:** CR-xx
- **Ngày đề xuất:** DD/MM/YYYY
- **Người đề xuất:** [Họ tên – Vai trò / Hoặc GVHD]
- **Phân loại cấp độ:** [ ] Cấp 1 (Nhỏ)  |  [ ] Cấp 2 (Trung bình)  |  [ ] Cấp 3 (Lớn)

#### 1. Nguồn phát sinh & Mô tả yêu cầu thay đổi
- **Nguồn phát sinh:** [Thành viên nội bộ / Góp ý GVHD / Phát sinh kỹ thuật khi thực nghiệm]
- **Mô tả chi tiết:** [Trình bày rõ nội dung muốn thêm, sửa hoặc loại bỏ]
- **Đối chiếu Out-of-Scope (Mục 6 tệp 02):** [Có thuộc danh mục Out-of-Scope không?]

#### 2. Phân tích tác động (Phạm vi – Tiến độ – Nhân lực – Rủi ro)
- **Tác động đến Phạm vi (WBS / Deliverables / AC):** [Liệt kê mã WBS, D0x, AC0x bị ảnh hưởng]
- **Tác động đến Tiến độ:** [Ước lượng số giờ/ngày phát sinh và ảnh hưởng tới hạn nộp]
- **Tác động đến Nhân lực & Công nghệ:** [Ai thực hiện? Có cần công nghệ/chi phí mới không?]
- **Tác động đến An toàn & Rủi ro:** [Đối chiếu Mục 8.4 tệp 02]

#### 3. Đề xuất phương án xử lý
- [Phương án A: Chấp nhận kèm điều chỉnh WBS / Phương án B: Thu hẹp phạm vi / Phương án C: Từ chối – đưa vào Out-of-Scope giai đoạn sau]

#### 4. Quyết định phê duyệt
- **Kết luận:** [ ] Chấp nhận  |  [ ] Chấp nhận có điều kiện  |  [ ] Hoãn  |  [ ] Từ chối (Out-of-Scope)
- **Người quyết định:** Nguyễn Đình Đạt (PM) [kèm ý kiến GVHD Cuong Do nếu là Cấp 3]
- **Lý do & Ghi chú triển khai:** [Nêu rõ căn cứ quyết định và các tệp Baseline cần cập nhật]
- **Ngày quyết định:** DD/MM/YYYY
```

---

### 2.6. Nhật ký thay đổi phạm vi (Scope Change Log)

| Mã CR | Ngày đề xuất | Người đề xuất | Tóm tắt nội dung thay đổi | Cấp độ | Trạng thái / Quyết định | Ngày chốt | Tài liệu / WBS bị ảnh hưởng |
| :---: | :---: | :--- | :--- | :---: | :--- | :---: | :--- |
| *CR-00* | *Khởi tạo* | *Nhóm `nhom6-66httt2`* | *Thiết lập Đường cơ sở phạm vi phiên bản `1.0` (tệp `01`–`04`, 38 gói WBS)* | *Baseline* | *Đang hoàn thiện xác nhận* | *Chờ chốt* | *`01_`, `02_`, `03_`, `04_`* |

*(Các yêu cầu thay đổi phát sinh trong quá trình thực hiện — bao gồm tình huống mô phỏng `[CR-01]` ở giai đoạn quản trị trên GitHub Projects — sẽ được `QA/PMO` cập nhật nối tiếp vào bảng này).*

---

## PHẦN 3: RÀ SOÁT ĐỒNG BỘ VÀ XÁC NHẬN PHẠM VI

### 3.1. Các đầu mục cần nhóm thống nhất để khóa Baseline v1.0

Nhằm đồng bộ hoàn toàn 4 tài liệu trong `nhom6-66httt2/projects/01-nckh/01-pham-vi-du-an/` trước khi triển khai giai đoạn tiếp theo:
1. **Nguyễn Đình Đạt (`PM`):** Hoàn thiện nội dung thực tế cho `01_tong_quan_va_muc_tieu.md` (xóa các phần giữ chỗ `[...]`, `[Điền]`), bổ sung mốc thời gian cụ thể của học phần để làm căn cứ lập lịch trình (`1.3.1`).
2. **Khuất Duy Sơn (`BA`):** Rà soát định dạng bảng Markdown của `02_tuyen_bo_pham_vi.md`, bỏ ghi chú tên tệp cũ ở dòng cuối và cập nhật bảng xác nhận Mục 10 sau khi cả nhóm đồng thuận.
3. **Cả nhóm (họp chốt Cấp 2):** Thống nhất chính thức 3 điểm kỹ thuật mở từ tệp `02` và `03`:
   - Ngưỡng đánh giá mục tiêu (`F1-score >= 0,80`, thời gian phản hồi `<= 5 giây`).
   - Phương án triển khai `D05` (Giao diện web Node.js hay kịch bản gọi API `FastAPI` / CLI) và việc có thử nghiệm `PyTorch` hay chỉ dùng `Scikit-learn`.
   - Nguồn dữ liệu mở cụ thể cho `D02` và vị trí lưu mã nguồn trong thư mục `nhom6-66httt2/`.

### 3.2. Bảng xác nhận Ma trận RACI và Quy trình kiểm soát phạm vi

| Vai trò | Họ và tên | Nội dung xác nhận | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Nhóm trưởng (`PM`)** | Nguyễn Đình Đạt | Xác nhận trách nhiệm `A` toàn dự án, các gói `A/R` và thẩm quyền phê duyệt CR | Chờ xác nhận |
| **Thành viên (`BA`)** | Khuất Duy Sơn | Xác nhận các gói `R` (`1.2.1`, `2.1.1`, `2.2.1`, `2.2.2`, `4.3.1`, `6.1.2`) và phối hợp CR | Chờ xác nhận |
| **Thành viên (`Dev/AI`)** | Chu Văn Minh | Xác nhận các gói `R` kỹ thuật (`1.2.2`, `2.1.2`, `2.3.x`, `3.x`, `4.x`, `5.3.1`, `6.1.2`) và phương án chia tải | Chờ xác nhận |
| **Thành viên (`QA/PMO`)** | Đỗ Mạnh Hùng | Người lập tài liệu; xác nhận các gói `R` (`1.2.3`, `1.3.2`, `5.x`, `6.2.2`) và vận hành Change Log | Đã hoàn thiện bản 1.0 |
| **Giảng viên hướng dẫn** | Cuong Do | Tham vấn / góp ý đối với các thay đổi phạm vi Cấp 3 (nếu phát sinh) | Chờ xác nhận (nếu cần) |
