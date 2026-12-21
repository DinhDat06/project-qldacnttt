# Checklist kiểm tra lịch biểu TH4

> Trạng thái kiểm tra ngày `21/12/2026`, đối chiếu bộ lịch ngày 0 `01/12/2026`. Checklist ghi nhận bằng chứng hiện có; các tiêu chí chưa đủ bằng chứng được giữ `[ ]`, không xem là nghiệm thu cuối.

## A. Phạm vi, quy đổi và mạng công việc

| Mã | Tiêu chí | Kết quả | Minh chứng / Vị trí đối chiếu |
|---|---|:---:|---|
| S01 | 100% gói WBS cấp 3 In-Scope có trong bảng quy đổi và bảng CPM, không Out-of-Scope. | [x] | Đối chiếu `01_quan_he_phu_thuoc_va_thoi_luong.md` mục 2 với `02_mang_cong_viec_va_duong_gang_cpm.md` mục 9.1: cùng 38 mã WBS; Issue #4 (CR-01) được loại khỏi baseline. |
| S02 | Công thức quy đổi dùng quỹ giờ khả dụng thực tế (không chia 8h/ngày). | [x] | Tệp 01 mục 1 dùng `D = ceil(E / quỹ giờ khả dụng/tuần × 7)`, 12 giờ/người/tuần (24 giờ với 2 người); không chia cho 8 giờ/ngày. |
| S03 | Đã tính ảnh hưởng lịch thi/tuần bận. | [x] | Tệp 01 mục 1 đặt Tuần Tết `01–07/02/2027` ở ngày 62–68, giảm quỹ còn 50%; bảng quy đổi đã điều chỉnh `4.3.1` thành D=11 và `3.3.2` thành D=8; bảng CPM dùng các Duration này. |
| S04 | Mọi quan hệ phụ thuộc có giải trình lý do; mạng là DAG, không vòng, không nút mồ côi. | [x] | Tệp 01 mục 2 nêu lý do cho từng quan hệ; mục 3 xác nhận DAG 38 nút, duy nhất nguồn `1.1.1`, đích `6.2.2`, không nút cô lập. Tệp 02 mục 9.1 ghi đã kiểm chứng các ràng buộc CPM. |

## B. Tính CPM và xác suất

| Mã | Tiêu chí | Kết quả | Minh chứng / Vị trí đối chiếu |
|---|---|:---:|---|
| S05 | Duyệt xuôi ES/EF đúng 100%. | [x] | `02_mang_cong_viec_va_duong_gang_cpm.md`, bảng CPM. Script Python tạm tính lại theo Duration và quan hệ; ES/EF khớp cả 38/38 gói. |
| S06 | Duyệt ngược LS/LF đúng 100%. | [x] | `02_mang_cong_viec_va_duong_gang_cpm.md`, bảng CPM. Script Python tạm tính lại; LS/LF khớp cả 38/38 gói. |
| S07 | TF và FF đúng, FF ≤ TF ở mọi gói. | [x] | `02_mang_cong_viec_va_duong_gang_cpm.md`, bảng CPM. Script Python tạm tính lại; TF/FF khớp cả 38/38 gói và mọi gói có `FF ≤ TF`. |
| S08 | Đường găng liên tục, tô nổi bật trên Mermaid PDM. | [x] | Tệp CPM, mục 9.2: 16 nút găng và 15 cạnh liên tiếp của chuỗi găng đều được tô đỏ trong Mermaid; script Python đối chiếu với chuỗi tại mục 9.2. |
| S09 | Đúng D_CP, σ_CP = √(Σσ²_D,i), xác suất P(X ≤ T) qua Z-score. | [x] | Tệp CPM, mục 9.3: `D_CP=100`, `Σσ²_D,i=14.6698`, `σ_CP=3.83`, `Z=(156−100)/3.83=+14.62`, xác suất `>99,99%`; xác suất so với hạn gốc 76 ngày: `Z=−6.27` (`P<0.01%`). |

## C. Gantt và Schedule Baseline

| Mã | Tiêu chí | Kết quả | Minh chứng / Vị trí đối chiếu |
|---|---|:---:|---|
| S10 | Gantt Mermaid khớp 100% ngày bắt đầu, thời lượng, đánh dấu `crit`. | [ ] | Tệp `03_bieu_do_gantt_va_toi_uu_tien_do.md` vẫn ghi hạn `25/05/2027`, kết thúc `31/03/2027` và CPM 101 ngày; chưa khớp với CPM mới (`05/05/2027`, `10/03/2027`, 100 ngày). Chờ Minh cập nhật Gantt; không sửa thay phần của Minh. |
| S11 | Fast Tracking & Crashing tác động đúng gói găng, có phân tích rework, tải nguồn lực, đường găng mới. | [ ] | Các kịch bản trong tệp Gantt hiện dựa trên lịch cũ (bao gồm `3.3.2` D=12); cần Minh tính lại theo lịch mới (`3.3.2` D=8, `4.3.1` D=11) trước khi xác nhận. |
| S12 | Schedule Baseline nằm trong khung thời gian cho phép của học phần và khớp Milestone. | [ ] | CPM mới kết thúc `10/03/2027`, sớm hơn hạn CR-02 `05/05/2027` 56 ngày; tệp 01 mục 6 ghi 17/17 Milestones đã đồng bộ Due Date, nhưng Gantt vẫn theo lịch cũ và CR-02 còn chờ duyệt nên chưa thể xác nhận baseline hoàn chỉnh/được duyệt. |

## D. GitHub Project, thành viên và quy trình

| Mã | Tiêu chí | Kết quả | Minh chứng / Vị trí đối chiếu |
|---|---|:---:|---|
| S13 | 100% Issue khớp Start/Target với baseline, gói găng gắn `critical-path`, có `images/roadmap_baseline.png`. | [ ] | Tệp 01 mục 6 và commit `085677b` ghi nhận PM đã đồng bộ 38/38 Issue (Estimate/Start/Target) và 17/17 Milestones; công cụ đọc Issue hiện có không trả về giá trị trường để kiểm tra từng ngày độc lập. Label `critical-path` chưa có và lọc trả về 0 Issue; `images/roadmap_baseline.png` chưa có. Chưa hoàn tất hai hạng mục sau. |
| S14 | 100% thành viên tự tham gia xây dựng/rà soát phần của mình và có ≥1 commit `[task04]` từ tài khoản cá nhân. | [x] | `git log origin/nhom6-66httt2 --format="%an | %ae | %s" --grep="[task04]"` cho thấy commit `[task04]` từ Đạt (`dat681120@gmail.com`), Hùng (`hd42715@gmail.com`), Minh (`chum0262@gmail.com`) và Sơn (`khuatd871@gmail.com`). |
| S15 | Không commit vào `main`, không sửa tệp gốc, không đẩy tệp rác. | [x] | Nhánh hiện tại là `nhom6-66httt2`; `git log origin/main --oneline --grep="[task04]"` không có kết quả. Rà soát diff nhánh không thấy `.pyc`, `__pycache__`, ZIP, dataset hoặc model; các tài liệu/ảnh ngoài thư mục TH4 là sản phẩm hợp lệ từ các phần trước, trong đó có Phần A theo prompt. |

## Lỗi/Sai khác phát hiện khi kiểm tra chéo

1. Tệp 03 của Minh vẫn dùng ngày kết thúc `31/03/2027`, hạn `25/05/2027`, D_CP `101` và D(`3.3.2`)=12; chưa khớp CPM mới. **Người phụ trách:** Minh cập nhật Gantt/kịch bản; không sửa thay phần của Minh.
2. Tệp 01 mục 6 và commit `085677b` ghi nhận Project #3 đã đồng bộ 38/38 Issue và 17/17 Milestones; công cụ đọc hiện có không trả về trường Project để kiểm tra từng giá trị độc lập. **Người phụ trách:** Đạt/PM xác nhận trên Project.
3. Label `critical-path` chưa tồn tại và hiện không có Issue nào mang label này. **Người phụ trách:** Đạt/chủ repo tạo label màu `#B60205` và gắn đúng 16 Issue găng.
4. Chưa có ảnh Roadmap thật `images/roadmap_baseline.png`; chờ Project được đồng bộ rồi chụp.
5. CR-02 vẫn ở trạng thái đề xuất/chờ duyệt; không tự chuyển trạng thái. S12 chưa được xác nhận là baseline đã duyệt.

## Việc còn lại

- Chờ Minh cập nhật Gantt và các kịch bản theo CPM mới; sau đó kiểm lại S10–S12.
- Kiểm tra độc lập 38 cặp Start/Target trên Project #3 khi có công cụ đọc trường Project phù hợp.
- Tạo label màu `#B60205` và gắn cho đúng 16 Issue găng; xác minh lại danh sách.
- Chụp ảnh thật Roadmap từ Project #3 và lưu tại `images/roadmap_baseline.png` sau khi dữ liệu ngày được xác nhận.
- Chờ CR-02 được duyệt; sau khi có các đầu vào trên, rà soát và cập nhật trạng thái checklist.
