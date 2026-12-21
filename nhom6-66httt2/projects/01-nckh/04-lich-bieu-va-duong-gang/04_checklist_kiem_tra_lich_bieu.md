# Checklist kiểm tra lịch biểu TH4

> Trạng thái kiểm tra ngày `21/12/2026`. Checklist ghi nhận bằng chứng hiện có; các tiêu chí chưa đủ bằng chứng được giữ `[ ]`, không xem là nghiệm thu cuối.

## A. Phạm vi, quy đổi và mạng công việc

| Mã | Tiêu chí | Kết quả | Minh chứng / Vị trí đối chiếu |
|---|---|:---:|---|
| S01 | 100% gói WBS cấp 3 In-Scope có trong bảng quy đổi và bảng CPM, không Out-of-Scope. | [ ] | `02_mang_cong_viec_va_duong_gang_cpm.md` có 38 gói CPM; chưa đối chiếu được bảng quy đổi vì đang chờ `01_quan_he_phu_thuoc_va_thoi_luong.md`. |
| S02 | Công thức quy đổi dùng quỹ giờ khả dụng thực tế (không chia 8h/ngày). | [ ] | Chờ `01_quan_he_phu_thuoc_va_thoi_luong.md` để kiểm tra công thức và bảng quy đổi đầy đủ 38 gói. |
| S03 | Đã tính ảnh hưởng lịch thi/tuần bận. | [ ] | Tệp CPM nêu giả định Tuần 7 còn 50% quỹ giờ và minh họa Duration tại mục tính tay; chờ tệp 01 để xác minh việc áp dụng cho toàn bộ các gói. |
| S04 | Mọi quan hệ phụ thuộc có giải trình lý do; mạng là DAG, không vòng, không nút mồ côi. | [ ] | Script Python tạm kiểm tra bảng CPM: 38 nút, không chu trình, nguồn duy nhất `1.1.1`, đích duy nhất `6.2.2`, không nút cô lập. Chờ tệp 01 để kiểm tra giải trình lý do của từng quan hệ. |

## B. Tính CPM và xác suất

| Mã | Tiêu chí | Kết quả | Minh chứng / Vị trí đối chiếu |
|---|---|:---:|---|
| S05 | Duyệt xuôi ES/EF đúng 100%. | [x] | `02_mang_cong_viec_va_duong_gang_cpm.md`, bảng CPM. Script Python tạm tính lại theo Duration và quan hệ; ES/EF khớp cả 38/38 gói. |
| S06 | Duyệt ngược LS/LF đúng 100%. | [x] | `02_mang_cong_viec_va_duong_gang_cpm.md`, bảng CPM. Script Python tạm tính lại; LS/LF khớp cả 38/38 gói. |
| S07 | TF và FF đúng, FF ≤ TF ở mọi gói. | [x] | `02_mang_cong_viec_va_duong_gang_cpm.md`, bảng CPM. Script Python tạm tính lại; TF/FF khớp cả 38/38 gói và mọi gói có `FF ≤ TF`. |
| S08 | Đường găng liên tục, tô nổi bật trên Mermaid PDM. | [x] | Tệp CPM, mục 9.2: 16 nút găng và 15 cạnh liên tiếp của chuỗi găng đều được tô đỏ trong Mermaid; script Python đối chiếu với chuỗi tại mục 9.2. |
| S09 | Đúng D_CP, σ_CP = √(Σσ²_D,i), xác suất P(X ≤ T) qua Z-score. | [x] | Tệp CPM, mục 9.3: `D_CP=101`, `Σσ²_D,i=14.6698`, tính lại `σ_CP=3.8301`, `Z=(156−101)/3.8301=14.3599`, xác suất ghi `>99,99%`. |

## C. Gantt và Schedule Baseline

| Mã | Tiêu chí | Kết quả | Minh chứng / Vị trí đối chiếu |
|---|---|:---:|---|
| S10 | Gantt Mermaid khớp 100% ngày bắt đầu, thời lượng, đánh dấu `crit`. | [x] | `03_bieu_do_gantt_va_toi_uu_tien_do.md`, mục 1. Script Python so sánh với CPM: ngày bắt đầu và Duration khớp 38/38; 16/16 gói găng được đánh dấu `crit`. |
| S11 | Fast Tracking & Crashing tác động đúng gói găng, có phân tích rework, tải nguồn lực, đường găng mới. | [x] | Tệp Gantt, mục 2. Script Python tính lại: trễ 7 ngày `108`; Fast Tracking `SS+4d` `93`; Crashing `D(3.3.2)=4` `93`; phương án kết hợp `93` ngày. Chuỗi găng sau các kịch bản được tính lại và mục 2 nêu rủi ro rework/tải nguồn lực. |
| S12 | Schedule Baseline nằm trong khung thời gian cho phép của học phần và khớp Milestone. | [ ] | Tệp Gantt, mục 3, kết thúc `31/03/2027`, trước hạn đề xuất `25/05/2027` 55 ngày. Chỉ xác nhận khi CR-02 trong `01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md` được duyệt; hiện CR-02 còn chờ duyệt. |

## D. GitHub Project, thành viên và quy trình

| Mã | Tiêu chí | Kết quả | Minh chứng / Vị trí đối chiếu |
|---|---|:---:|---|
| S13 | 100% Issue khớp Start/Target với baseline, gói găng gắn `critical-path`, có `images/roadmap_baseline.png`. | [ ] | Roadmap công khai Project #3 hiện chưa có thanh ngày cho các Issue; truy vấn nhãn `critical-path` trả về 0 Issue và nhãn chưa tồn tại; tệp `images/roadmap_baseline.png` chưa có. Chờ PM đồng bộ ngày, người có quyền ghi tạo/gắn nhãn, rồi mới chụp ảnh thật. |
| S14 | 100% thành viên tự tham gia xây dựng/rà soát phần của mình và có ≥1 commit `[task04]` từ tài khoản cá nhân. | [ ] | `git log origin/nhom6-66httt2 --format="%an | %ae | %s" --grep="[task04]"`: đã có commit của Hùng, Minh, Sơn; chưa thấy commit `[task04]` của Đạt. |
| S15 | Không commit vào `main`, không sửa tệp gốc, không đẩy tệp rác. | [x] | Nhánh hiện tại là `nhom6-66httt2`; `git log origin/main --oneline --grep="[task04]"` không có kết quả. Rà soát diff nhánh không thấy `.pyc`, `__pycache__`, ZIP, dataset hoặc model; các tài liệu/ảnh ngoài thư mục TH4 là sản phẩm hợp lệ từ các phần trước, trong đó có Phần A theo prompt. |

## Lỗi/Sai khác phát hiện khi kiểm tra chéo

1. Tệp `01_quan_he_phu_thuoc_va_thoi_luong.md` chưa có trong thư mục TH4; S01–S04 chưa thể nghiệm thu đầy đủ. **Người phụ trách:** Sơn (tệp 02/quan hệ) và nhóm cung cấp bản đã push.
2. Các Issue trong Project #3 chưa hiển thị ngày Start/Target trên Roadmap; không chụp ảnh baseline khi dữ liệu chưa đúng. **Người phụ trách:** Đạt/PM đồng bộ Project.
3. Label `critical-path` chưa có; chưa thể gắn cho 16 Issue do phiên GitHub hiện đăng xuất và môi trường không có `gh`. **Người phụ trách:** Đạt/chủ repo cấp quyền hoặc thực hiện trên GitHub.
4. Chưa có ảnh Roadmap thật `images/roadmap_baseline.png`; chờ ngày Project được đồng bộ rồi chụp từ Roadmap View.
5. Chưa thấy commit `[task04]` từ Đạt; S14 còn thiếu bằng chứng đóng góp của thành viên này.
6. CR-02 vẫn ở trạng thái đề xuất/chờ duyệt; không tự chuyển trạng thái. Vì vậy S12 chưa đạt điều kiện xác nhận.

## Việc còn lại

- Chờ tệp 01 và Project #3 được cập nhật đủ 38 cặp Start/Target theo baseline.
- Tạo label màu `#B60205` và gắn cho đúng 16 Issue găng; xác minh lại danh sách.
- Chụp ảnh thật Roadmap từ Project #3 và lưu tại `images/roadmap_baseline.png`.
- Chờ commit `[task04]` của Đạt; sau đó kiểm tra lại S14.
- Chờ CR-02 được duyệt; sau khi có các đầu vào trên, rà soát và cập nhật trạng thái checklist.
