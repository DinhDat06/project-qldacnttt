# 02. Bảng ánh xạ WBS → GitHub Issues

## Phạm vi và cách đọc

Nguồn WBS: [`03_wbs_phan_ra_cong_viec.md`](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), gồm 38 gói công việc cấp 3. Số liệu dưới đây được đối chiếu trực tiếp với GitHub Issues và [Project #3](https://github.com/users/DinhDat06/projects/3) ngày **28/12/2026**.

**Hiện trạng xác minh:** 38/38 gói WBS có Issue tương ứng (#1–#3 và #5–#39), **đạt truy vết 100% WBS → Issue**. Issue #4 là CR-01 (đã từ chối, Out-of-Scope), không phải gói WBS nên không tính vào ma trận.

- 38/38 Issue có Assignee, Milestone (WBS cấp 2), `Estimate`, `Start date`, `Target date` và `Status` trên Project #3.
- `Estimate` là giá trị E của bảng PERT ([Task 03](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md)); ngày lấy theo Schedule Baseline ([Task 04](../04-lich-bieu-va-duong-gang/03_bieu_do_gantt_va_toi_uu_tien_do.md)).
- Cột Phụ thuộc ghi theo mạng công việc Task 04 (quy đổi mã WBS sang số Issue).

## Ma trận WBS → Issue

| Mã WBS | Tên gói công việc | Mã & Link Issue | Milestone | Người thực hiện (R - GitHub Username) | Estimate (giờ) | Start Date | Target Date | Phụ thuộc (Depends on) | Trạng thái |
|---|---|---|---|---|---:|---|---|---|---|
| 1.1.1 | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`) | [#1](https://github.com/DinhDat06/project-qldacnttt/issues/1) | WBS 1.1 - Khởi tạo dự án và tổ chức nhóm | `SonKhuat080706` | 3.17 | 01/12/2026 | 02/12/2026 | Không có | Done (đóng 12/12/2026) |
| 1.1.2 | Hoàn thiện tài liệu Tổng quan và Mục tiêu SMART (`01_tong_quan_va_muc_tieu.md`) | [#3](https://github.com/DinhDat06/project-qldacnttt/issues/3) | WBS 1.1 - Khởi tạo dự án và tổ chức nhóm | `DinhDat06` | 5.17 | 03/12/2026 | 06/12/2026 | #1 | Done (đóng 14/12/2026) |
| 1.1.3 | Xác định và phân tích các bên liên quan (Stakeholders) | [#5](https://github.com/DinhDat06/project-qldacnttt/issues/5) | WBS 1.1 - Khởi tạo dự án và tổ chức nhóm | `DinhDat06` | 3.17 | 03/12/2026 | 04/12/2026 | #1 | Done (đóng 14/12/2026) |
| 1.2.1 | Xây dựng và thống nhất Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md`) | [#2](https://github.com/DinhDat06/project-qldacnttt/issues/2) | WBS 1.2 - Hoạch định và kiểm soát phạm vi | `SonKhuat080706` | 6.33 | 07/12/2026 | 10/12/2026 | #1, #3 | Done (đóng 12/12/2026) |
| 1.2.2 | Xây dựng Cây WBS và Từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | [#6](https://github.com/DinhDat06/project-qldacnttt/issues/6) | WBS 1.2 - Hoạch định và kiểm soát phạm vi | `minhhihi01` | 12.33 | 11/12/2026 | 18/12/2026 | #2 | Done (đóng 14/12/2026) |
| 1.2.3 | Xây dựng Ma trận RACI và Quy trình kiểm soát thay đổi phạm vi (`04_raci_va_kiem_soat_pham_vi.md`) | [#7](https://github.com/DinhDat06/project-qldacnttt/issues/7) | WBS 1.2 - Hoạch định và kiểm soát phạm vi | `glitchez1761` | 8.33 | 19/12/2026 | 23/12/2026 | #2, #6 | Done (đóng 14/12/2026) |
| 1.3.1 | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện | [#8](https://github.com/DinhDat06/project-qldacnttt/issues/8) | WBS 1.3 - Quản lý tiến độ, rủi ro và điều phối | `DinhDat06` | 8.33 | 19/12/2026 | 23/12/2026 | #6 | Todo |
| 1.3.2 | Nhận diện, theo dõi và xử lý rủi ro dự án (dữ liệu, kỹ thuật, tiến độ) | [#9](https://github.com/DinhDat06/project-qldacnttt/issues/9) | WBS 1.3 - Quản lý tiến độ, rủi ro và điều phối | `glitchez1761` | 6.33 | 24/12/2026 | 27/12/2026 | #8 | Done (đóng 14/12/2026) |
| 1.3.3 | Tổ chức họp nhóm định kỳ, kiểm soát thay đổi phạm vi và báo cáo GVHD | [#10](https://github.com/DinhDat06/project-qldacnttt/issues/10) | WBS 1.3 - Quản lý tiến độ, rủi ro và điều phối | `DinhDat06` | 12.67 | 26/12/2026 | 02/01/2027 | #7, #8 | Todo |
| 2.1.1 | Khảo sát bài toán tấn công Phishing và hạn chế các phương pháp hiện có | [#11](https://github.com/DinhDat06/project-qldacnttt/issues/11) | WBS 2.1 - Khảo sát bài toán và nghiên cứu AI | `SonKhuat080706` | 12.33 | 03/12/2026 | 10/12/2026 | #1 | Todo |
| 2.1.2 | Nghiên cứu, lựa chọn thuật toán AI phù hợp (`Scikit-learn` / `PyTorch`) | [#12](https://github.com/DinhDat06/project-qldacnttt/issues/12) | WBS 2.1 - Khảo sát bài toán và nghiên cứu AI | `DinhDat06` | 8.67 | 11/12/2026 | 16/12/2026 | #11 | Todo |
| 2.2.1 | Đặc tả yêu cầu chức năng (kiểm tra URL, xử lý đầu vào, fallback khi web không truy cập được) | [#13](https://github.com/DinhDat06/project-qldacnttt/issues/13) | WBS 2.2 - Phân tích yêu cầu và ràng buộc | `SonKhuat080706` | 8.33 | 11/12/2026 | 15/12/2026 | #11 | Todo |
| 2.2.2 | Xác định yêu cầu phi chức năng, ngưỡng đánh giá đề xuất và ràng buộc an toàn/quyền riêng tư | [#14](https://github.com/DinhDat06/project-qldacnttt/issues/14) | WBS 2.2 - Phân tích yêu cầu và ràng buộc | `SonKhuat080706` | 8.33 | 16/12/2026 | 20/12/2026 | #13, #5 | Todo |
| 2.3.1 | Thiết kế kiến trúc tổng thể (Tiền xử lý, Mô hình AI, Thành phần xử lý/FastAPI, Giao diện Web) | [#15](https://github.com/DinhDat06/project-qldacnttt/issues/15) | WBS 2.3 - Thiết kế kiến trúc nguyên mẫu | `SonKhuat080706` | 8.67 | 21/12/2026 | 26/12/2026 | #12, #13, #14 | Todo |
| 2.3.2 | Thiết kế luồng xử lý dữ liệu, định dạng kết quả dự đoán và cơ chế xử lý lỗi truy cập | [#16](https://github.com/DinhDat06/project-qldacnttt/issues/16) | WBS 2.3 - Thiết kế kiến trúc nguyên mẫu | `glitchez1761` | 8.33 | 27/12/2026 | 31/12/2026 | #15 | Todo |
| 3.1.1 | Tìm kiếm, lựa chọn và thu thập tập dữ liệu URL/website có nhãn `Phishing` và `Legitimate` | [#17](https://github.com/DinhDat06/project-qldacnttt/issues/17) | WBS 3.1 - Thu thập và chuẩn bị bộ dữ liệu | `SonKhuat080706` | 8.67 | 11/12/2026 | 16/12/2026 | #11 | Done (đóng 21/12/2026) |
| 3.1.2 | Kiểm tra, làm sạch, xử lý trùng lặp/mất cân bằng và tách tập huấn luyện – kiểm thử độc lập | [#18](https://github.com/DinhDat06/project-qldacnttt/issues/18) | WBS 3.1 - Thu thập và chuẩn bị bộ dữ liệu | `glitchez1761` | 9.00 | 17/12/2026 | 22/12/2026 | #17 | Todo |
| 3.2.1 | Xây dựng bộ trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host) | [#19](https://github.com/DinhDat06/project-qldacnttt/issues/19) | WBS 3.2 - Phân tích và trích xuất đặc trưng | `minhhihi01` | 12.67 | 23/12/2026 | 30/12/2026 | #18 | Todo (mở lại 28/12/2026; đã có module, chờ #18) |
| 3.2.2 | Xây dựng bộ trích xuất thông tin công khai của website (có giới hạn an toàn, fallback về URL) | [#20](https://github.com/DinhDat06/project-qldacnttt/issues/20) | WBS 3.2 - Phân tích và trích xuất đặc trưng | `minhhihi01` | 13.33 | 01/01/2027 | 08/01/2027 | #16, #18 | Todo |
| 3.3.1 | Huấn luyện mô hình AI cơ sở với `Scikit-learn` và lưu thông số tái hiện | [#21](https://github.com/DinhDat06/project-qldacnttt/issues/21) | WBS 3.3 - Huấn luyện và đánh giá mô hình AI | `minhhihi01` | 12.67 | 31/12/2026 | 07/01/2027 | #18, #19 | Todo |
| 3.3.2 | Thử nghiệm, so sánh các mô hình/thuật toán bổ sung (`Scikit-learn` mở rộng hoặc `PyTorch`) | [#22](https://github.com/DinhDat06/project-qldacnttt/issues/22) | WBS 3.3 - Huấn luyện và đánh giá mô hình AI | `minhhihi01` | 13.33 | 08/01/2027 | 15/01/2027 | #21 | Todo |
| 3.3.3 | Đánh giá hiệu năng mô hình trên tập kiểm thử độc lập và đóng gói mô hình lựa chọn | [#23](https://github.com/DinhDat06/project-qldacnttt/issues/23) | WBS 3.3 - Huấn luyện và đánh giá mô hình AI | `glitchez1761` | 9.00 | 16/01/2027 | 21/01/2027 | #22 | Todo |
| 4.1.1 | Chuẩn bị môi trường Python (`>= 3.10`), thư viện AI, `FastAPI` và `Node.js` (`>= 18.x` nếu triển khai UI) | [#24](https://github.com/DinhDat06/project-qldacnttt/issues/24) | WBS 4.1 - Thiết lập môi trường và cấu trúc mã nguồn | `glitchez1761` | 6.33 | 03/12/2026 | 06/12/2026 | #1 | Todo |
| 4.1.2 | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm `nhom6-66httt2` | [#25](https://github.com/DinhDat06/project-qldacnttt/issues/25) | WBS 4.1 - Thiết lập môi trường và cấu trúc mã nguồn | `glitchez1761` | 4.50 | 07/12/2026 | 09/12/2026 | #24 | Todo |
| 4.2.1 | Xây dựng chức năng tiếp nhận URL, kiểm tra định dạng đầu vào và trích xuất đặc trưng | [#26](https://github.com/DinhDat06/project-qldacnttt/issues/26) | WBS 4.2 - Xây dựng thành phần xử lý và dự đoán | `DinhDat06` | 10.33 | 31/12/2026 | 06/01/2027 | #25, #19 | Todo |
| 4.2.2 | Tích hợp mô hình AI nạp dự đoán và cung cấp API (`FastAPI`) hoặc giao diện gọi mô hình | [#27](https://github.com/DinhDat06/project-qldacnttt/issues/27) | WBS 4.2 - Xây dựng thành phần xử lý và dự đoán | `minhhihi01` | 12.67 | 22/01/2027 | 29/01/2027 | #26, #23 | Todo |
| 4.3.1 | Xây dựng giao diện web minh họa (`Node.js` nếu triển khai) hoặc kịch bản chạy thử qua API/CLI | [#28](https://github.com/DinhDat06/project-qldacnttt/issues/28) | WBS 4.3 - Xây dựng giao diện minh họa | `SonKhuat080706` | 12.67 | 30/01/2027 | 09/02/2027 | #16, #27 | Todo |
| 4.3.2 | Tích hợp luồng đầu-cuối (nhập URL, xử lý lỗi truy cập/định dạng, hiển thị kết quả dự đoán) | [#29](https://github.com/DinhDat06/project-qldacnttt/issues/29) | WBS 4.3 - Xây dựng giao diện minh họa | `glitchez1761` | 9.00 | 10/02/2027 | 15/02/2027 | #27, #28, #20 | Todo |
| 5.1.1 | Xây dựng kế hoạch kiểm thử đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | [#30](https://github.com/DinhDat06/project-qldacnttt/issues/30) | WBS 5.1 - Lập kế hoạch và bộ kịch bản kiểm thử | `DinhDat06` | 8.33 | 21/12/2026 | 25/12/2026 | #14 | Todo |
| 5.1.2 | Thiết kế bộ kịch bản kiểm thử (`Phishing`, `Legitimate`, URL sai/rỗng, website không truy cập được) | [#31](https://github.com/DinhDat06/project-qldacnttt/issues/31) | WBS 5.1 - Lập kế hoạch và bộ kịch bản kiểm thử | `SonKhuat080706`, `glitchez1761` | 8.33 | 26/12/2026 | 28/12/2026 | #30 | Todo |
| 5.2.1 | Thực thi kiểm thử chức năng kiểm tra URL, xử lý lỗi đầu vào và lỗi kết nối website | [#32](https://github.com/DinhDat06/project-qldacnttt/issues/32) | WBS 5.2 - Thực thi kiểm thử hệ thống | `DinhDat06`, `SonKhuat080706` | 12.33 | 16/02/2027 | 19/02/2027 | #31, #29 | Todo |
| 5.2.2 | Đo thời gian phản hồi, đánh giá chỉ số mô hình (`Accuracy`, `Precision`, `Recall`, `F1`, `Confusion Matrix`) | [#33](https://github.com/DinhDat06/project-qldacnttt/issues/33) | WBS 5.2 - Thực thi kiểm thử hệ thống | `DinhDat06` | 9.00 | 16/02/2027 | 21/02/2027 | #29, #23, #31 | Todo |
| 5.3.1 | Ghi nhận lỗi, khắc phục và kiểm thử lại các kịch bản bị ảnh hưởng | [#34](https://github.com/DinhDat06/project-qldacnttt/issues/34) | WBS 5.3 - Xử lý lỗi và nghiệm thu phạm vi | `glitchez1761`, `minhhihi01` | 12.67 | 22/02/2027 | 25/02/2027 | #32, #33 | Todo |
| 5.3.2 | Lập báo cáo kiểm thử – đánh giá (`D6`) và đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | [#35](https://github.com/DinhDat06/project-qldacnttt/issues/35) | WBS 5.3 - Xử lý lỗi và nghiệm thu phạm vi | `glitchez1761` | 8.67 | 26/02/2027 | 03/03/2027 | #34 | Todo |
| 6.1.1 | Tổng hợp báo cáo tổng kết dự án/NCKH (bao gồm phân tích kết quả và các hạn chế còn tồn tại) | [#39](https://github.com/DinhDat06/project-qldacnttt/issues/39) | WBS 6.1 - Hoàn thiện tài liệu | `DinhDat06` | 6.33 | 04/03/2027 | 07/03/2027 | #35, #9 | Todo |
| 6.1.2 | Hoàn thiện tài liệu hướng dẫn cài đặt và sử dụng (`D6`) kèm kiểm chứng chạy thử độc lập | [#36](https://github.com/DinhDat06/project-qldacnttt/issues/36) | WBS 6.1 - Hoàn thiện tài liệu | `SonKhuat080706`, `minhhihi01` | 8.67 | 13/02/2027 | 15/02/2027 | #29, #24 | Todo |
| 6.2.1 | Chuẩn bị slide thuyết trình và kịch bản trình diễn kiểm tra URL từ đầu đến cuối | [#37](https://github.com/DinhDat06/project-qldacnttt/issues/37) | WBS 6.2 - Trình diễn và bàn giao | `SonKhuat080706`, `minhhihi01` | 8.67 | 22/02/2027 | 24/02/2027 | #33, #36 | Todo |
| 6.2.2 | Rà soát kho lưu trữ nhánh `nhom6-66httt2` theo checklist `README.md` và nộp Pull Request cho GVHD | [#38](https://github.com/DinhDat06/project-qldacnttt/issues/38) | WBS 6.2 - Trình diễn và bàn giao | `DinhDat06`, `glitchez1761` | 8.33 | 08/03/2027 | 10/03/2027 | #39, #36, #37, #10 | Todo |

## Việc còn lại

1. Phần "Phụ thuộc công việc" trong mô tả của các Issue sau khác mạng công việc Task 04, cần người phụ trách sửa trên GitHub:

| Issue | Mã WBS | Mô tả Issue đang ghi | Theo mạng Task 04 |
|---|---|---|---|
| [#2](https://github.com/DinhDat06/project-qldacnttt/issues/2) | 1.2.1 | #1 | #1, #3 |
| [#11](https://github.com/DinhDat06/project-qldacnttt/issues/11) | 2.1.1 | Không có | #1 |
| [#14](https://github.com/DinhDat06/project-qldacnttt/issues/14) | 2.2.2 | #13 | #5, #13 |
| [#24](https://github.com/DinhDat06/project-qldacnttt/issues/24) | 4.1.1 | Không có | #1 |
| [#26](https://github.com/DinhDat06/project-qldacnttt/issues/26) | 4.2.1 | #25 | #19, #25 |
| [#27](https://github.com/DinhDat06/project-qldacnttt/issues/27) | 4.2.2 | #26 | #23, #26 |
| [#28](https://github.com/DinhDat06/project-qldacnttt/issues/28) | 4.3.1 | #27 | #16, #27 |
| [#29](https://github.com/DinhDat06/project-qldacnttt/issues/29) | 4.3.2 | #27, #28 | #20, #27, #28 |
| [#30](https://github.com/DinhDat06/project-qldacnttt/issues/30) | 5.1.1 | #29 | #14 |
| [#33](https://github.com/DinhDat06/project-qldacnttt/issues/33) | 5.2.2 | #29 | #23, #29, #31 |
| [#39](https://github.com/DinhDat06/project-qldacnttt/issues/39) | 6.1.1 | #35 | #9, #35 |
| [#36](https://github.com/DinhDat06/project-qldacnttt/issues/36) | 6.1.2 | #35 | #24, #29 |
| [#37](https://github.com/DinhDat06/project-qldacnttt/issues/37) | 6.2.1 | #36 | #33, #36 |
| [#38](https://github.com/DinhDat06/project-qldacnttt/issues/38) | 6.2.2 | #37 | #10, #36, #37, #39 |

2. Mô tả của các Issue #16, #17, #18, #19, #20, #21, #22, #23, #27, #28, #29, #30, #31, #32, #33, #34, #35, #36, #37, #38 còn ghi khoảng ngày cũ, khác `Start date`/`Target date` trên Project; cần sửa hoặc bỏ dòng ngày trong mô tả.
3. Issue #39 đã được đổi tên đúng gói WBS 6.1.1 ngày 28/12/2026, nhưng phần mô tả, deliverable và tiêu chí nghiệm thu vẫn nói về README; PM cần sửa tiếp.
4. Các gói đã bắt đầu làm nhưng còn ở `Todo` cần được kéo sang `In Progress` hoặc `In Review` theo thực tế; ví dụ #19 được ghi `In Review` trong bình luận ngày 28/12/2026 nhưng thẻ trên Project vẫn ở `Todo`.
