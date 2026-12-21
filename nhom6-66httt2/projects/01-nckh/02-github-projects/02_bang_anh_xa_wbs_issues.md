# 02. Bảng ánh xạ WBS → GitHub Issues

## Phạm vi và cách đọc

Nguồn WBS: [`03_wbs_phan_ra_cong_viec.md`](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), gồm 38 gói công việc cấp 3. Đối chiếu với GitHub Issues và Project #3 (các view hiện có).

**Hiện trạng xác minh:** có 25 Issue WBS (#1, #2, #3, #5–#26) cho 25/38 gói (65,8%); còn 13 gói chưa có Issue tương ứng. Issue #4 là CR-01, không phải gói WBS nên không tính vào ma trận. Vì vậy bảng bao phủ đủ mã WBS nhưng **chưa đạt yêu cầu truy vết 100% WBS → Issue**.

- Cột Milestone ghi GitHub milestone thực tế được gắn vào Issue. #1 và #2 chưa gắn milestone; #3, #5–#25 đã gắn milestone theo WBS cấp 2. Issue #26 thuộc WBS 4.2 nhưng chưa gắn milestone vì milestone này chưa được tạo.
- Estimate, Start Date và Target Date của các Issue đang ánh xạ chưa được nhập trên Project #3; tổng Estimate theo nhóm trạng thái hiển thị 0. Issue #16–#23 có ghi ước lượng/ngày trong mô tả, nhưng đây không phải giá trị Project fields.
- Với gói chưa có Issue, không suy đoán assignee, phụ thuộc, trạng thái hoặc ngày.

## Ma trận WBS → Issue

| Mã WBS | Tên gói công việc | Mã & Link Issue | Milestone | Người thực hiện (R - GitHub Username) | Estimate | Start Date | Target Date | Phụ thuộc (Depends on) | Trạng thái |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| 1.1.1 | Thiết lập nhánh nhóm và lập danh sách phân công nhiệm vụ (`danhsachnhom.md`) | [#1](https://github.com/DinhDat06/project-qldacnttt/issues/1) | Chưa gắn | `SonKhuat080706` | Chưa nhập | Chưa nhập | Chưa nhập | Không có | Done (closed) |
| 1.1.2 | Hoàn thiện tài liệu Tổng quan và Mục tiêu SMART (`01_tong_quan_va_muc_tieu.md`) | [#3](https://github.com/DinhDat06/project-qldacnttt/issues/3) | WBS 1.1 - Khởi tạo dự án và tổ chức nhóm | `DinhDat06` | Chưa nhập | Chưa nhập | Chưa nhập | #1 | Todo |
| 1.1.3 | Xác định và phân tích các bên liên quan (Stakeholders) | [#5](https://github.com/DinhDat06/project-qldacnttt/issues/5) | WBS 1.1 - Khởi tạo dự án và tổ chức nhóm | `DinhDat06` | Chưa nhập | Chưa nhập | Chưa nhập | #1 | Todo |
| 1.2.1 | Xây dựng và thống nhất Tuyên bố phạm vi dự án (`02_tuyen_bo_pham_vi.md`) | [#2](https://github.com/DinhDat06/project-qldacnttt/issues/2) | Chưa gắn | `SonKhuat080706` | Chưa nhập | Chưa nhập | Chưa nhập | #1 | Done (closed) |
| 1.2.2 | Xây dựng Cây WBS và Từ điển WBS (`03_wbs_phan_ra_cong_viec.md`) | [#6](https://github.com/DinhDat06/project-qldacnttt/issues/6) | WBS 1.2 - Hoạch định và kiểm soát phạm vi | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #2 | Todo |
| 1.2.3 | Xây dựng Ma trận RACI và Quy trình kiểm soát thay đổi phạm vi (`04_raci_va_kiem_soat_pham_vi.md`) | [#7](https://github.com/DinhDat06/project-qldacnttt/issues/7) | WBS 1.2 - Hoạch định và kiểm soát phạm vi | `glitchez1761` | 8.33 giờ (PERT; chưa đồng bộ Project) | Chưa nhập | Chưa nhập | #2, #6 | Done (closed) |
| 1.3.1 | Lập kế hoạch tiến độ, phân bổ công việc và theo dõi các mốc thực hiện | [#8](https://github.com/DinhDat06/project-qldacnttt/issues/8) | WBS 1.3 - Quản lý tiến độ, rủi ro và điều phối | `DinhDat06` | Chưa nhập | Chưa nhập | Chưa nhập | #6 | Todo |
| 1.3.2 | Nhận diện, theo dõi và xử lý rủi ro dự án (dữ liệu, kỹ thuật, tiến độ) | [#9](https://github.com/DinhDat06/project-qldacnttt/issues/9) | WBS 1.3 - Quản lý tiến độ, rủi ro và điều phối | `glitchez1761` | 6.33 giờ (PERT; chưa đồng bộ Project) | Chưa nhập | Chưa nhập | #8 | Done (closed) |
| 1.3.3 | Tổ chức họp nhóm định kỳ, kiểm soát thay đổi phạm vi và báo cáo GVHD | [#10](https://github.com/DinhDat06/project-qldacnttt/issues/10) | WBS 1.3 - Quản lý tiến độ, rủi ro và điều phối | `DinhDat06` | Chưa nhập | Chưa nhập | Chưa nhập | #7, #8 | Todo |
| 2.1.1 | Khảo sát bài toán tấn công Phishing và hạn chế các phương pháp hiện có | [#11](https://github.com/DinhDat06/project-qldacnttt/issues/11) | WBS 2.1 - Khảo sát bài toán và nghiên cứu AI | `SonKhuat080706` | Chưa nhập | Chưa nhập | Chưa nhập | Không có | Todo |
| 2.1.2 | Nghiên cứu, lựa chọn thuật toán AI phù hợp (`Scikit-learn` / `PyTorch`) | [#12](https://github.com/DinhDat06/project-qldacnttt/issues/12) | WBS 2.1 - Khảo sát bài toán và nghiên cứu AI | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #11 | Todo |
| 2.2.1 | Đặc tả yêu cầu chức năng (kiểm tra URL, xử lý đầu vào, fallback khi web không truy cập được) | [#13](https://github.com/DinhDat06/project-qldacnttt/issues/13) | WBS 2.2 - Phân tích yêu cầu và ràng buộc | `SonKhuat080706` | Chưa nhập | Chưa nhập | Chưa nhập | #11 | Todo |
| 2.2.2 | Xác định yêu cầu phi chức năng, ngưỡng đánh giá đề xuất và ràng buộc an toàn/quyền riêng tư | [#14](https://github.com/DinhDat06/project-qldacnttt/issues/14) | WBS 2.2 - Phân tích yêu cầu và ràng buộc | `SonKhuat080706` | Chưa nhập | Chưa nhập | Chưa nhập | #13 | Todo |
| 2.3.1 | Thiết kế kiến trúc tổng thể hệ thống — sơ đồ thành phần, ranh giới và kết nối | [#15](https://github.com/DinhDat06/project-qldacnttt/issues/15) | WBS 2.3 - Thiết kế kiến trúc nguyên mẫu | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #12, #13, #14 | Todo; tài liệu thiết kế đã tạo tại [`05_thiet_ke_kien_truc_va_luong_du_lieu.md`](../01-pham-vi-du-an/05_thiet_ke_kien_truc_va_luong_du_lieu.md) |
| 2.3.2 | Thiết kế luồng dữ liệu, API schema, kết quả dự đoán và xử lý lỗi/fallback | [#16](https://github.com/DinhDat06/project-qldacnttt/issues/16) | WBS 2.3 - Thiết kế kiến trúc nguyên mẫu | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #15 | Todo; tài liệu thiết kế đã tạo tại [`05_thiet_ke_kien_truc_va_luong_du_lieu.md`](../01-pham-vi-du-an/05_thiet_ke_kien_truc_va_luong_du_lieu.md) |
| 3.1.1 | Tìm kiếm, lựa chọn và thu thập dữ liệu URL có nhãn | [#17](https://github.com/DinhDat06/project-qldacnttt/issues/17) | WBS 3.1 - Thu thập và chuẩn bị bộ dữ liệu | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #11 | Todo |
| 3.1.2 | Kiểm tra, làm sạch, xử lý trùng lặp/mất cân bằng và tách tập huấn luyện – kiểm thử độc lập | [#18](https://github.com/DinhDat06/project-qldacnttt/issues/18) | WBS 3.1 - Thu thập và chuẩn bị bộ dữ liệu | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #17 | Todo |
| 3.2.1 | Xây dựng bộ trích xuất đặc trưng cấu trúc URL (Lexical, Domain, Host) | [#19](https://github.com/DinhDat06/project-qldacnttt/issues/19) | WBS 3.2 - Phân tích và trích xuất đặc trưng | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #18 | Todo |
| 3.2.2 | Xây dựng bộ trích xuất thông tin công khai của website (có giới hạn an toàn, fallback về URL) | [#20](https://github.com/DinhDat06/project-qldacnttt/issues/20) | WBS 3.2 - Phân tích và trích xuất đặc trưng | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #16, #18 | Todo |
| 3.3.1 | Huấn luyện mô hình AI cơ sở với `Scikit-learn` và lưu thông số tái hiện | [#21](https://github.com/DinhDat06/project-qldacnttt/issues/21) | WBS 3.3 - Huấn luyện và đánh giá mô hình AI | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #18, #19 | Todo |
| 3.3.2 | Thử nghiệm, so sánh các mô hình/thuật toán bổ sung (`Scikit-learn` mở rộng hoặc `PyTorch`) | [#22](https://github.com/DinhDat06/project-qldacnttt/issues/22) | WBS 3.3 - Huấn luyện và đánh giá mô hình AI | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #21 | Todo |
| 3.3.3 | Đánh giá hiệu năng mô hình trên tập kiểm thử độc lập và đóng gói mô hình lựa chọn | [#23](https://github.com/DinhDat06/project-qldacnttt/issues/23) | WBS 3.3 - Huấn luyện và đánh giá mô hình AI | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | #22 | Todo |
| 4.1.1 | Chuẩn bị môi trường Python (`>= 3.10`), thư viện AI, `FastAPI` và `Node.js` (`>= 18.x` nếu triển khai UI) | [#24](https://github.com/DinhDat06/project-qldacnttt/issues/24) | WBS 4.1 - Thiết lập môi trường và cấu trúc mã nguồn | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | Không có | Todo |
| 4.1.2 | Thiết lập cấu trúc thư mục mã nguồn và quy chuẩn Git trên nhánh nhóm `nhom6-66httt2` | [#25](https://github.com/DinhDat06/project-qldacnttt/issues/25) | WBS 4.1 - Thiết lập môi trường và cấu trúc mã nguồn | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trong WBS | Todo |
| 4.2.1 | Xây dựng chức năng tiếp nhận URL, kiểm tra định dạng đầu vào và trích xuất đặc trưng | [#26](https://github.com/DinhDat06/project-qldacnttt/issues/26) | Chưa gắn (Milestone WBS 4.2 chưa tạo) | `minhhihi01` | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trong WBS | Todo |
| 4.2.2 | Tích hợp mô hình AI nạp dự đoán và cung cấp API (`FastAPI`) hoặc giao diện gọi mô hình | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 4.3.1 | Xây dựng giao diện web minh họa (`Node.js` nếu triển khai) hoặc kịch bản chạy thử qua API/CLI | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 4.3.2 | Tích hợp luồng đầu-cuối (nhập URL, xử lý lỗi truy cập/định dạng, hiển thị kết quả dự đoán) | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 5.1.1 | Xây dựng kế hoạch kiểm thử đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 5.1.2 | Thiết kế bộ kịch bản kiểm thử (`Phishing`, `Legitimate`, URL sai/rỗng, website không truy cập được) | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 5.2.1 | Thực thi kiểm thử chức năng kiểm tra URL, xử lý lỗi đầu vào và lỗi kết nối website | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 5.2.2 | Đo thời gian phản hồi, đánh giá chỉ số mô hình (`Accuracy`, `Precision`, `Recall`, `F1`, `Confusion Matrix`) | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 5.3.1 | Ghi nhận lỗi, khắc phục và kiểm thử lại các kịch bản bị ảnh hưởng | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 5.3.2 | Lập báo cáo kiểm thử – đánh giá (`D06`) và đối chiếu tiêu chí nghiệm thu `AC01`–`AC09` | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 6.1.1 | Tổng hợp báo cáo tổng kết dự án/NCKH (bao gồm phân tích kết quả và các hạn chế còn tồn tại) | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 6.1.2 | Hoàn thiện tài liệu hướng dẫn cài đặt và sử dụng (`D07`) kèm kiểm chứng chạy thử độc lập | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 6.2.1 | Chuẩn bị slide thuyết trình và kịch bản trình diễn kiểm tra URL từ đầu đến cuối | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |
| 6.2.2 | Rà soát kho lưu trữ nhánh `nhom6-66httt2` theo checklist `README.md` và nộp Pull Request cho GVHD | Chưa có Issue | Chưa cấu hình | Chưa có | Chưa nhập | Chưa nhập | Chưa nhập | Chưa khai báo trên Issue | Chưa có Issue |

## Việc cần nhóm bổ sung để đạt truy vết 100%

1. Tạo/cập nhật Issue cho 13 gói đang thiếu theo phân công thực tế; mỗi thành viên tự cập nhật Issue thuộc phần mình phụ trách.
2. Điền Estimate, Start Date và Target Date trên Project sau khi nhóm chốt effort và baseline lịch; giữ phụ thuộc và trạng thái đồng bộ với dữ liệu GitHub.
3. Issue #16 ghi trong mô tả 4 ngày, 2026-12-12 đến 2026-12-14; Issue #17 ghi 8 giờ, 2026-12-08 đến 2026-12-14; Issue #18 ghi 8 giờ, 2026-12-12 đến 2026-12-21; Issue #19 ghi 12 giờ, 2026-12-14 đến 2026-12-18; Issue #20 ghi 12 giờ, 2026-12-15 đến 2026-12-21; Issue #21 ghi 12 giờ, 2026-12-17 đến 2026-12-21; Issue #22 ghi 12 giờ, 2026-12-18 đến 2026-12-21; Issue #23 ghi 8 giờ, 2026-12-20 đến 2026-12-21. Các dữ liệu này chưa được nhập vào Project fields nên vẫn để Chưa nhập trong ma trận.
4. Mỗi thành viên tự cập nhật dòng WBS của mình sau khi Issue/Project có dữ liệu, đồng thời tạo commit `[task02]` bằng tài khoản của mình theo yêu cầu bài.
5. Đối chiếu lại tất cả 38 dòng; bổ sung ảnh minh chứng theo tài liệu cấu hình Project.
