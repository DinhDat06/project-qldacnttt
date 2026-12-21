# 01. Quan Hệ Phụ Thuộc Và Thời Lượng Công Việc (Task 04)

- **Dự án:** Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
- **Nhóm:** `nhom6-66httt2` — Lớp: `QLDACNTT-66HTTT2`
- **Người phụ trách:** Nguyễn Đình Đạt (`DinhDat06` — PM)

---

## 1. Quy ước lịch làm việc

- **Ngày 0 (Khởi động):** Thứ Ba `01/12/2026`.
- **Khung thời gian mục tiêu (`T_mục tiêu`):** `156 ngày` (≈ `22,29 tuần`), hạn chót `05/05/2027` *(theo đề xuất **CR-02** — gia hạn từ hạn gốc `14/02/2027` = `76 ngày` tính từ `01/12/2026`, đang chờ GVHD/nhóm trưởng duyệt)*.
- **Quỹ giờ khả dụng:** `16 giờ rảnh/tuần × Focus Factor 0,75 = 12 giờ hữu dụng/người/tuần`. Gói có `n` người phụ trách dùng tổng quỹ `12 × n` giờ/tuần.
- **Tuần bận (Lịch Tết/thi):** **Tuần Tết (`01–07/02/2027`, ngày 62–68, sát Tết Đinh Mùi `06/02/2027`)** chỉ còn `50%` quỹ giờ (`6 giờ/người/tuần`). Các tuần khác dùng `12 giờ/người/tuần`.
- **Công thức quy đổi Effort → Duration (KHÔNG chia cho `8 giờ/ngày`):**
  $$D \text{ (ngày lịch)} = \left\lceil \frac{E}{\sum \text{giờ khả dụng/tuần}} \times 7 \right\rceil$$
  - *Ví dụ 1 (tuần bình thường):* Gói `1.1.1` (`E = 3.17h`, 1 người = `12h/tuần`) → $D = \lceil 3.17 / 12 \times 7 \rceil = \lceil 1.85 \rceil = 2 \text{ ngày}$.
  - *Ví dụ 2 (chạm tuần bận):* Gói `4.3.1` (`E = 12.67h`, 1 người) nếu tính bình thường là $\lceil 12.67 / 12 \times 7 \rceil = 8 \text{ ngày}$, nhưng vì thực hiện từ `30/01/2027` xuyên qua **Tuần Tết (`01–07/02/2027`, ngày 62–68)** chỉ còn `6h/tuần` nên thời lượng giãn thành **`11 ngày`**.
- **Quy ước ngày:** `Start Date = Ngày 0 + ES`; `Target Date = Ngày 0 + EF − 1`.

---

## 2. Bảng quy đổi Effort – Duration và Quan hệ phụ thuộc (38 gói WBS Cấp 3)

| Mã WBS | Issue | Tên gói công việc | Phụ trách (R) | Effort E (h) | Quỹ khả dụng/tuần (h/w) | Duration D (ngày) | Predecessors & Loại (FS/SS/FF, Lag) | Lý do phụ thuộc kỹ thuật |
| :--- | :---: | :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| `1.1.1` | `#1` | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ | `SonKhuat080706` | 3.17 | 12 | 2 | — | Gói khởi đầu dự án, không có tiền nhiệm. |
| `1.1.2` | `#3` | Hoàn thiện tài liệu Tổng quan và Mục tiêu SMART | `DinhDat06` | 5.17 | 12 | 4 | `1.1.1(FS)` | Cần danh sách thành viên và nhánh nhóm để xác định người phụ trách. |
| `1.1.3` | `#5` | Xác định và phân tích các bên liên quan (Stakeholders) | `DinhDat06` | 3.17 | 12 | 2 | `1.1.1(FS)` | Cần cấu trúc nhóm và vai trò ban đầu trước khi phân tích Stakeholders. |
| `1.2.1` | `#2` | Xây dựng và thống nhất Tuyên bố phạm vi dự án | `SonKhuat080706` | 6.33 | 12 | 4 | `1.1.1(FS), 1.1.2(FS)` | Cần mục tiêu SMART và bối cảnh từ `1.1.2` để chốt phạm vi In/Out-of-Scope. |
| `1.2.2` | `#6` | Xây dựng Cây WBS và Từ điển WBS | `minhhihi01` | 12.33 | 12 | 8 | `1.2.1(FS)` | Phải có danh mục Deliverables và ranh giới phạm vi từ `1.2.1` mới phân rã WBS. |
| `1.2.3` | `#7` | Xây dựng Ma trận RACI và Quy trình kiểm soát thay đổi phạm vi | `glitchez1761` | 8.33 | 12 | 5 | `1.2.1(FS), 1.2.2(FS)` | Ma trận RACI ánh xạ trực tiếp 38 gói WBS từ `1.2.2`. |
| `1.3.1` | `#8` | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc | `DinhDat06` | 8.33 | 12 | 5 | `1.2.2(FS)` | Cần cây WBS 3 cấp từ `1.2.2` để lập lịch trình chi tiết. |
| `1.3.2` | `#9` | Nhận diện, theo dõi và xử lý rủi ro dự án | `glitchez1761` | 6.33 | 12 | 4 | `1.3.1(FS)` | Cần kế hoạch tiến độ và phân bổ gói việc để nhận diện rủi ro trễ hạn. |
| `1.3.3` | `#10` | Tổ chức họp nhóm định kỳ, kiểm soát thay đổi và báo cáo GVHD | `DinhDat06` | 12.67 | 12 | 8 | `1.2.3(FS+2d), 1.3.1(FS)` | Lag `+2d` sau `1.2.3` để chờ GVHD duyệt RACI/quy trình CR trước khi vận hành. |
| `2.1.1` | `#11` | Khảo sát bài toán tấn công Phishing và hạn chế các phương pháp hiện có | `SonKhuat080706` | 12.33 | 12 | 8 | `1.1.1(FS)` | Bắt đầu khảo sát học thuật ngay sau khi tổ chức xong nhóm. |
| `2.1.2` | `#12` | Nghiên cứu, lựa chọn thuật toán AI phù hợp | `DinhDat06` | 8.67 | 12 | 6 | `2.1.1(FS)` | Cần kết quả khảo sát bài toán và hạn chế phương pháp cũ từ `2.1.1`. |
| `2.2.1` | `#13` | Đặc tả yêu cầu chức năng | `SonKhuat080706` | 8.33 | 12 | 5 | `2.1.1(FS)` | Dựa trên phân tích bài toán Phishing để đặc tả luồng kiểm tra URL. |
| `2.2.2` | `#14` | Xác định yêu cầu phi chức năng, ngưỡng đánh giá và ràng buộc an toàn | `SonKhuat080706` | 8.33 | 12 | 5 | `2.2.1(FS), 1.1.3(FS)` | Cần yêu cầu chức năng và nhu cầu Stakeholders để chốt ngưỡng F1, latency. |
| `2.3.1` | `#15` | Thiết kế kiến trúc tổng thể | `SonKhuat080706` | 8.67 | 12 | 6 | `2.1.2(FS), 2.2.1(FS), 2.2.2(FS)` | Cần thuật toán đã chọn và đặc tả chức năng/phi chức năng để vẽ kiến trúc. |
| `2.3.2` | `#16` | Thiết kế luồng xử lý dữ liệu, định dạng kết quả và xử lý lỗi | `glitchez1761` | 8.33 | 12 | 5 | `2.3.1(FS)` | Chi tiết hóa luồng dữ liệu và API schema từ kiến trúc tổng thể `2.3.1`. |
| `3.1.1` | `#17` | Tìm kiếm, lựa chọn và thu thập tập dữ liệu URL/website | `SonKhuat080706` | 8.67 | 12 | 6 | `2.1.1(FS)` | Cần hiểu rõ đặc điểm dữ liệu Phishing/Legitimate từ khảo sát `2.1.1`. |
| `3.1.2` | `#18` | Kiểm tra, làm sạch, xử lý trùng lặp/mất cân bằng và chia tập | `glitchez1761` | 9.00 | 12 | 6 | `3.1.1(FS)` | Phải có tập dữ liệu thô từ `3.1.1` mới tiến hành làm sạch và chia train/test. |
| `3.2.1` | `#19` | Xây dựng bộ trích xuất đặc trưng cấu trúc URL | `minhhihi01` | 12.67 | 12 | 8 | `3.1.2(FS)` | Cần tập dữ liệu sạch từ `3.1.2` để trích xuất và kiểm chứng đặc trưng URL. |
| `3.2.2` | `#20` | Xây dựng bộ trích xuất thông tin công khai của website (có fallback) | `minhhihi01` | 13.33 | 12 | 8 | `2.3.2(FS), 3.1.2(FS)` | Cần cơ chế fallback từ `2.3.2` và dữ liệu sạch từ `3.1.2`. |
| `3.3.1` | `#21` | Huấn luyện mô hình AI cơ sở với Scikit-learn | `minhhihi01` | 12.67 | 12 | 8 | `3.1.2(FS), 3.2.1(FS)` | Cần tập train sạch và bộ đặc trưng URL từ `3.2.1` để huấn luyện baseline. |
| `3.3.2` | `#22` | Thử nghiệm, so sánh các mô hình/thuật toán bổ sung | `minhhihi01` | 13.33 | 12 | 8 | `3.3.1(FS)` | So sánh các mô hình mở rộng trên cùng baseline `3.3.1`. |
| `3.3.3` | `#23` | Đánh giá hiệu năng mô hình trên tập kiểm thử độc lập và đóng gói | `glitchez1761` | 9.00 | 12 | 6 | `3.3.2(FS)` | Chọn và đóng gói mô hình tốt nhất sau khi so sánh ở `3.3.2`. |
| `4.1.1` | `#24` | Chuẩn bị môi trường Python, thư viện AI, FastAPI và Node.js | `glitchez1761` | 6.33 | 12 | 4 | `1.1.1(FS)` | Thiết lập môi trường phát triển ngay sau khi ổn định tổ chức nhóm. |
| `4.1.2` | `#25` | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git | `glitchez1761` | 4.50 | 12 | 3 | `4.1.1(FS)` | Cần môi trường và danh sách gói phụ thuộc trước khi khóa cấu trúc repo. |
| `4.2.1` | `#26` | Xây dựng chức năng tiếp nhận URL, kiểm tra định dạng và trích xuất đặc trưng | `DinhDat06` | 10.33 | 12 | 7 | `4.1.2(FS), 3.2.1(FS)` | Cần cấu trúc mã nguồn chuẩn và module trích xuất đặc trưng URL `3.2.1`. |
| `4.2.2` | `#27` | Tích hợp mô hình AI nạp dự đoán và cung cấp API (FastAPI) | `minhhihi01` | 12.67 | 12 | 8 | `4.2.1(FS), 3.3.3(FS)` | Cần module xử lý đầu vào `4.2.1` và tệp mô hình đã đóng gói `3.3.3`. |
| `4.3.1` | `#28` | Xây dựng giao diện web minh họa | `SonKhuat080706` | 12.67 | 12 | 11 | `2.3.2(FS), 4.2.2(FS)` | Cần hợp đồng API `2.3.2` và endpoint FastAPI `4.2.2` (chạm Tuần Tết `01–07/02` nên D=11). |
| `4.3.2` | `#29` | Tích hợp luồng đầu-cuối | `glitchez1761` | 9.00 | 12 | 6 | `4.2.2(FS), 4.3.1(FS), 3.2.2(FS)` | Ghép nối hoàn chỉnh API, Web UI và module trích xuất website `3.2.2`. |
| `5.1.1` | `#30` | Xây dựng kế hoạch kiểm thử đối chiếu tiêu chí nghiệm thu | `DinhDat06` | 8.33 | 12 | 5 | `2.2.2(FS)` | Bám sát ngưỡng phi chức năng và tiêu chí nghiệm thu đã chốt ở `2.2.2`. |
| `5.1.2` | `#31` | Thiết kế bộ kịch bản kiểm thử | `SonKhuat080706+glitchez1761` | 8.33 | 24 | 3 | `5.1.1(FS)` | Viết các ca kiểm thử chi tiết dựa trên kế hoạch `5.1.1`. |
| `5.2.1` | `#32` | Thực thi kiểm thử chức năng kiểm tra URL và xử lý lỗi | `DinhDat06+SonKhuat080706` | 12.33 | 24 | 4 | `5.1.2(FS), 4.3.2(FS)` | Cần bộ test cases `5.1.2` và hệ thống tích hợp hoàn chỉnh `4.3.2`. |
| `5.2.2` | `#33` | Đo thời gian phản hồi, đánh giá chỉ số mô hình | `DinhDat06` | 9.00 | 12 | 6 | `4.3.2(FS), 3.3.3(FS), 5.1.2(FS)` | Đo latency trên hệ thống tích hợp và metrics của mô hình `3.3.3`. |
| `5.3.1` | `#34` | Ghi nhận lỗi, khắc phục và kiểm thử lại | `glitchez1761+minhhihi01` | 12.67 | 24 | 4 | `5.2.1(FS), 5.2.2(FS)` | Tổng hợp lỗi từ kết quả chạy thử chức năng và hiệu năng để sửa & re-test. |
| `5.3.2` | `#35` | Lập báo cáo kiểm thử – đánh giá và đối chiếu tiêu chí nghiệm thu | `glitchez1761` | 8.67 | 12 | 6 | `5.3.1(FS)` | Chỉ lập báo cáo nghiệm thu sau khi đã khắc phục và kiểm thử lại xong. |
| `6.1.1` | `#39` | Tổng hợp báo cáo tổng kết dự án/NCKH | `DinhDat06` | 6.33 | 12 | 4 | `5.3.2(FS), 1.3.2(FS)` | Cần số liệu báo cáo kiểm thử `5.3.2` và sổ rủi ro `1.3.2` để tổng kết. |
| `6.1.2` | `#36` | Hoàn thiện tài liệu hướng dẫn cài đặt và sử dụng kèm chạy thử | `SonKhuat080706+minhhihi01` | 8.67 | 24 | 3 | `4.3.2(FF), 4.1.1(FS)` | `4.3.2(FF)`: hướng dẫn sử dụng hoàn tất cùng lúc với bản tích hợp cuối. |
| `6.2.1` | `#37` | Chuẩn bị slide thuyết trình và kịch bản trình diễn | `SonKhuat080706+minhhihi01` | 8.67 | 24 | 3 | `5.2.2(FS), 6.1.2(SS)` | `6.1.2(SS)`: bắt đầu soạn kịch bản demo song song khi viết hướng dẫn sử dụng. |
| `6.2.2` | `#38` | Rà soát kho lưu trữ nhánh nhóm và nộp Pull Request cho GVHD | `DinhDat06+glitchez1761` | 8.33 | 24 | 3 | `6.1.1(FS), 6.1.2(FS), 6.2.1(FS), 1.3.3(FS)` | Gói kết thúc dự án: kiểm tra toàn bộ tài liệu, slide và báo cáo trước khi nộp PR. |

---

## 3. Kiểm tra mạng công việc (DAG)

- **Tính không chu trình (DAG):** Mạng gồm 38 nút, không có vòng lặp; thứ tự topo hợp lệ bắt đầu từ `1.1.1` và kết thúc tại `6.2.2` (đã kiểm chứng ES/EF/LS/LF/TF/FF khớp 100%).
- **Không nút mồ côi:** Duy nhất `1.1.1` không có tiền nhiệm; duy nhất `6.2.2` không có công việc kế tiếp.
- **Các loại quan hệ đã sử dụng:** `FS` (chủ đạo), `SS` (`6.2.1` theo `6.1.2(SS)`), `FF` (`6.1.2` theo `4.3.2(FF)`), và `FS+2d` (`1.3.3` sau `1.2.3`). Quan hệ `SF` không sử dụng vì không phát sinh ràng buộc ngược trong dự án.

---

## 4. Ghi chú đối chiếu TH3

- **Issue `#4` (`CR-01`):** Đã bị từ chối vì Out-of-Scope nên loại khỏi baseline 38 gói.
- **Issue `#39` (`WBS-6.1.1`):** Trên GitHub đang mang tên *"Hoàn thiện tài liệu README"*, trong khi Từ điển WBS mô tả `6.1.1` là *"Tổng hợp báo cáo tổng kết dự án/NCKH"* — cần PM đối chiếu thống nhất.
- **Sai khác trạng thái đóng/mở:** Một số Issue đã đóng sớm trên GitHub nhưng khai phụ thuộc vào Issue chưa đóng (ví dụ `#9` phụ thuộc `#8`, `#19` phụ thuộc `#18`) — ghi nhận là sai khác cần PM rà soát lại trạng thái thực tế.

---

## 5. Giả định và rủi ro lịch biểu

- **Giả định quỹ giờ:** `12 giờ/người/tuần`, riêng **Tuần Tết (`01–07/02/2027`, ngày 62–68)** giảm còn `50%` (`6 giờ/người/tuần`) — cần cả nhóm xác nhận lịch nghỉ Tết/thi thực tế.
- **Giới hạn CPM:** Lịch biểu hiện tại chạy trên ràng buộc logic + quỹ giờ từng gói, **chưa cân bằng tải giữa các gói chạy song song (Resource Leveling)**.
- **Phần nằm ngoài `E`:** `26 giờ` đào tạo/Pair Work và quỹ dự phòng `15%` (`51.90 giờ`) chưa cộng vào `E` của từng gói; được quản trị thông qua phần dự trữ `56 ngày` của dự án.

---

## 6. Đồng bộ GitHub Project

- **Trạng thái đồng bộ:** **Đã hoàn tất 100%** qua `gh` CLI (`gh project item-edit` & `gh api`):
  - **38/38 Issue WBS** (`#1`–`#3`, `#5`–`#39`, bao gồm cả việc thêm `#39` vào Project #3) đã được cập nhật đầy đủ `Estimate` (`E`), `Start date` và `Target date` khớp 100% bảng chuẩn.
  - **17/17 Milestones** (WBS Cấp 2) đã được cập nhật `Due Date` mới.
- **Bảng Milestone → Due Date mới đã đồng bộ:**

| Milestone (WBS Cấp 2) | Due Date mới |
|---|---|
| `1.1 Khởi tạo dự án và tổ chức nhóm` | `06/12/2026` |
| `1.2 Hoạch định và Kiểm soát phạm vi dự án` | `23/12/2026` |
| `1.3 Quản lý tiến độ, rủi ro và điều phối thực hiện` | `02/01/2027` |
| `2.1 Khảo sát bài toán và nghiên cứu giải pháp AI` | `16/12/2026` |
| `2.2 Phân tích yêu cầu và ràng buộc hệ thống` | `20/12/2026` |
| `2.3 Thiết kế kiến trúc nguyên mẫu hệ thống` | `31/12/2026` |
| `3.1 Thu thập và Chuẩn bị bộ dữ liệu` | `22/12/2026` |
| `3.2 Phân tích và Trích xuất đặc trưng` | `08/01/2027` |
| `3.3 Huấn luyện và Đánh giá mô hình AI` | `21/01/2027` |
| `4.1 Thiết lập môi trường và cấu trúc mã nguồn` | `09/12/2026` |
| `4.2 Xây dựng Thành phần xử lý và dự đoán` | `29/01/2027` |
| `4.3 Xây dựng Giao diện minh họa hoặc phương án chạy thử thay thế` | `15/02/2027` |
| `5.1 Lập kế hoạch và Bộ kịch bản kiểm thử` | `28/12/2026` |
| `5.2 Thực thi kiểm thử hệ thống và đánh giá mô hình` | `21/02/2027` |
| `5.3 Xử lý lỗi và Nghiệm thu phạm vi` | `03/03/2027` |
| `6.1 Hoàn thiện tài liệu báo cáo và hướng dẫn sử dụng` | `07/03/2027` |
| `6.2 Trình diễn, Rà soát và Bàn giao dự án` | `10/03/2027` |
