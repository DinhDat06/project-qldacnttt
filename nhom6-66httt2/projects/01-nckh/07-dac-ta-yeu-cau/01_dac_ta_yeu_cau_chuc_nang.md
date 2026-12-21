# 01. Đặc tả yêu cầu chức năng (SRS / Use Cases) (WBS 2.2.1, Issue #13)

> **Người phụ trách:** `SonKhuat080706` (BA). **Trạng thái:** bản nháp ngày 21/12/2026, chờ nhóm rà soát.
> **Căn cứ:** `01-pham-vi-du-an/02_tuyen_bo_pham_vi.md` (sản phẩm `D4`, `D5` và tiêu chí nghiệm thu mục 4), hợp đồng API và luồng dự đoán tại `01-pham-vi-du-an/05_thiet_ke_kien_truc_va_luong_du_lieu.md`, tài liệu khảo sát `05-khao-sat-nghien-cuu-ai/01_khao_sat_bai_toan_phishing.md`.
> **Quy ước:** giá trị số ghi "đề xuất" là do BA đề xuất để nhóm chốt; tài liệu 05 đã yêu cầu các giá trị này phải được thống nhất trước khi triển khai. Yêu cầu phi chức năng (hiệu năng, timeout, an toàn, quyền riêng tư) nằm ở tài liệu `02_yeu_cau_phi_chuc_nang_va_an_toan.md` (Issue #14).

## 1. Mục đích và phạm vi

Hệ thống nhận **một URL** từ người dùng, phân tích và trả về kết quả phân loại **Phishing** hoặc **Legitimate** kèm mức rủi ro và các dấu hiệu cảnh báo chính, thông qua Web UI (`D5`) và Backend API FastAPI (`D4`). Đây là bản nguyên mẫu để học tập và demo cục bộ.

## 2. Tác nhân

| Tác nhân | Mô tả | Tương tác |
|---|---|---|
| Người dùng cuối | Người muốn kiểm tra một URL có đáng ngờ không | Nhập URL ở Web UI, xem kết quả |
| Hệ thống (API và mô hình) | Thành phần tự động xử lý yêu cầu | Kiểm tra URL, tính đặc trưng, dự đoán |
| Nhóm phát triển | Huấn luyện và đóng gói mô hình ngoại tuyến | Không phải chức năng người dùng; nằm ngoài SRS này (xem kiến trúc, tài liệu 06) |

## 3. Sơ đồ ca sử dụng

```mermaid
flowchart LR
  U(["Người dùng cuối"])
  subgraph SYS["Hệ thống kiểm tra URL Phishing"]
    UC1["UC-01 Kiểm tra một URL"]
    UC2["UC-02 Xem kết quả và dấu hiệu cảnh báo"]
    UC3["UC-03 Xử lý URL không hợp lệ"]
    UC4["UC-04 Xử lý website không truy cập được"]
    UC5["UC-05 Xem tài liệu API (Swagger)"]
  end
  U --> UC1
  U --> UC2
  U --> UC5
  UC1 -. "include" .-> UC2
  UC1 -. "extend: đầu vào sai" .-> UC3
  UC1 -. "extend: trang không truy cập được" .-> UC4
```

## 4. Mô tả ca sử dụng

### UC-01. Kiểm tra một URL

| Mục | Nội dung |
|---|---|
| Mục tiêu | Biết một URL được hệ thống đánh giá là Phishing hay Legitimate |
| Tiền điều kiện | Web UI mở được và API đang chạy; mô hình đã nạp thành công |
| Luồng chính | 1) Người dùng nhập một URL và bấm Kiểm tra. 2) UI gửi `POST /api/v1/predictions` với `{"url": "..."}`. 3) API kiểm tra và chuẩn hóa URL. 4) Hệ thống tính đặc trưng theo schema mô hình. 5) Mô hình dự đoán nhãn và xác suất. 6) API trả kết quả có cấu trúc. 7) UI hiển thị kết quả (UC-02). |
| Luồng thay thế | URL sai: UC-03. Website không truy cập được khi cần tải trang: UC-04. Mô hình chưa sẵn sàng: trả `model_unavailable` (FR-09). |
| Hậu điều kiện | Người dùng nhận được kết quả hoặc thông báo lỗi rõ ràng; không có thay đổi dữ liệu người dùng được lưu lâu dài |

### UC-02. Xem kết quả và dấu hiệu cảnh báo

| Mục | Nội dung |
|---|---|
| Mục tiêu | Hiểu mức rủi ro và lý do ở mức tóm tắt |
| Luồng chính | UI hiển thị trạng thái **An toàn**, **Nghi ngờ** hoặc **Nguy hiểm**, điểm rủi ro, phạm vi phân tích (`url_only` hoặc `url_and_page`), danh sách dấu hiệu cảnh báo chính và câu lưu ý kết quả chỉ mang tính tham khảo |
| Hậu điều kiện | Người dùng có thể nhập URL khác để kiểm tra tiếp |

### UC-03. Xử lý URL không hợp lệ

| Mục | Nội dung |
|---|---|
| Kích hoạt | URL rỗng, thiếu scheme, scheme không phải `http`/`https`, sai cú pháp, thiếu host, có ký tự điều khiển, nhúng credential, vượt độ dài tối đa hoặc trỏ tới địa chỉ nội bộ |
| Luồng chính | API trả `400 invalid_url` ngay, **không thực hiện truy cập mạng**; UI hiển thị thông báo lỗi bằng tiếng Việt và giữ nguyên nội dung ô nhập để người dùng sửa |
| Hậu điều kiện | Không có dự đoán nào được tạo |

### UC-04. Xử lý website không truy cập được

| Mục | Nội dung |
|---|---|
| Kích hoạt | Chế độ `url_and_page` đang bật và việc đọc trang bị timeout, lỗi DNS/TLS, bị chặn bởi chính sách hoặc máy chủ đích không phản hồi |
| Luồng chính | Nếu mô hình hỗ trợ chế độ chỉ dùng URL: hệ thống trả dự đoán `analysis_mode: "url_only"` kèm cảnh báo `page_unavailable`. Nếu không hỗ trợ: trả `analysis_unavailable`, không tạo dự đoán giả |
| Hậu điều kiện | Người dùng biết kết quả dựa trên phạm vi dữ liệu nào, hoặc biết rằng chưa phân tích được |

### UC-05. Xem tài liệu API

Người dùng hoặc người chấm mở Swagger UI do FastAPI sinh tự động để xem và thử endpoint. Đây là phương án dự phòng cho giao diện (khớp tài liệu thiết kế và mục 5.4 của file 01 TH3).

## 5. Yêu cầu chức năng

Mức ưu tiên: **P1** = bắt buộc để nghiệm thu, **P2** = nên có nếu còn thời gian.

| Mã | Yêu cầu | Ưu tiên | Căn cứ |
|---|---|:---:|---|
| FR-01 | Hệ thống tiếp nhận **một URL** mỗi lượt qua Web UI và qua endpoint `POST /api/v1/predictions` | P1 | 02 mục 3 (`D4`, `D5`); tài liệu 05 |
| FR-02 | Hệ thống kiểm tra đầu vào **trước khi** xử lý và từ chối nếu: rỗng; thiếu scheme; scheme không phải `http`/`https`; sai cú pháp hoặc thiếu host; chứa ký tự điều khiển; nhúng credential (`user:pass@`); vượt độ dài tối đa (đề xuất 2.048 ký tự); host là địa chỉ nội bộ hoặc đặc biệt (loopback, private, link-local). Trả `400 invalid_url` và không truy cập mạng | P1 | 02 mục 4, tiêu chí 3 (xử lý ngoại lệ); tài liệu 05 |
| FR-03 | Hệ thống chuẩn hóa URL hợp lệ (bỏ khoảng trắng đầu/cuối, chuẩn hóa chữ hoa/thường của host) trước khi tính đặc trưng, và dùng **cùng một hàm tính đặc trưng** với lúc huấn luyện | P1 | Tài liệu 06 mục 2 |
| FR-04 | Hệ thống trích xuất đặc trưng theo đúng schema của mô hình đã nạp. Chế độ mặc định `url_only` chỉ dùng đặc trưng tính từ chuỗi URL | P1 | 02 mục 5.1; tài liệu 06 mục 5 |
| FR-05 | Hệ thống trả nhãn `Phishing` hoặc `Legitimate`, điểm rủi ro `risk_score` (0 đến 100) và `confidence` nếu mô hình cung cấp xác suất có ý nghĩa | P1 | 02 mục 3 (`D4`); tài liệu 05 |
| FR-06 | Hệ thống gán mức rủi ro `low`, `medium`, `high` theo ngưỡng cấu hình và UI hiển thị tương ứng **An toàn**, **Nghi ngờ**, **Nguy hiểm**. Ngưỡng được kiểm thử cùng mô hình (WBS 3.3.3) | P1 | 02 mục 4, tiêu chí 3 (3 trạng thái); tài liệu 05 |
| FR-07 | Hệ thống trả danh sách dấu hiệu cảnh báo chính (`signals`) dưới dạng mã và giải thích ngắn; không chứa HTML thô hay dữ liệu nhạy cảm | P2 | 02 mục 3 (`D5`: dấu hiệu cảnh báo); tài liệu 05 |
| FR-08 | Khi website đích không truy cập được (chỉ áp dụng nếu bật đọc trang), hệ thống hạ về `url_only` kèm `page_unavailable` nếu mô hình hỗ trợ; nếu không thì trả `analysis_unavailable` | P1 | Issue #13; tài liệu 05 |
| FR-09 | Hệ thống trả lỗi cùng cấu trúc JSON với mã rõ ràng: `invalid_url` (400), `request_too_large` (413), `rate_limited` (429), `model_unavailable` (503), `analysis_unavailable` (503), `internal_error` (500); không lộ stack trace | P1 | Tài liệu 05 |
| FR-10 | Web UI có ô nhập một URL, nút Kiểm tra, trạng thái đang xử lý, vùng hiển thị kết quả và thông báo lỗi bằng tiếng Việt; chạy được trên trình duyệt phổ biến (Chrome, Edge, Firefox) | P1 | 02 mục 4, tiêu chí 3 |
| FR-11 | Mỗi lượt xử lý có `request_id` do máy chủ sinh, có trong cả kết quả thành công và lỗi | P2 | Tài liệu 05 |
| FR-12 | Mọi kết quả hiển thị kèm tuyên bố: kết quả chỉ hỗ trợ tham khảo, không bảo đảm website an toàn | P1 | Tài liệu 05 |
| FR-13 | API có tài liệu tự sinh (Swagger UI) và có thể gọi thử mà không cần giao diện | P2 | 02 mục 3 (`D4`) |

### Quy tắc ánh xạ kết quả sang giao diện (đề xuất)

| `risk_level` | Trạng thái hiển thị | Ghi chú |
|---|---|---|
| `low` | An toàn | Vẫn kèm tuyên bố tham khảo (FR-12) |
| `medium` | Nghi ngờ | Khuyên người dùng thận trọng |
| `high` | Nguy hiểm | Khuyên không nhập thông tin cá nhân |

Ngưỡng cụ thể giữa ba mức chỉ chốt sau khi đo mô hình (WBS 3.3.3) vì phụ thuộc phân phối điểm của mô hình đã huấn luyện.

## 6. Ngoài phạm vi chức năng

Theo mục 5.2 của `02_tuyen_bo_pham_vi.md` và khuyến nghị chuẩn hóa trong phần 3 của `04_raci_va_kiem_soat_pham_vi.md`:

- Không có tiện ích mở rộng trình duyệt (Browser Extension) và không có ứng dụng di động native; V1.0 chỉ có Web UI (`D5`).
- Không kiểm tra hàng loạt nhiều URL trong một lượt (nếu cần sẽ thiết kế endpoint riêng và qua quy trình thay đổi).
- Không có tài khoản người dùng, không lưu lịch sử kiểm tra của người dùng.
- Không chặn truy cập ở cấp mạng, không tích hợp vào hệ điều hành hay tường lửa.
- Không xử lý tấn công ngoài Phishing URL/website (mã độc nhị phân, DDoS, SQL Injection, lừa đảo qua giọng nói hoặc SMS không chứa URL).
- Không đăng nhập, không gửi form, không chạy script hay tải tệp từ website đích (chi tiết ở tài liệu yêu cầu phi chức năng).
- Không thu thập dữ liệu cá nhân nhạy cảm của người dùng cuối.

## 7. Ma trận truy vết

| Yêu cầu | Sản phẩm | Tiêu chí nghiệm thu (02 mục 4) | Thiết kế | Kiểm thử dự kiến |
|---|---|---|---|---|
| FR-01, FR-02, FR-09 | D4 | Mục 3: xử lý đúng định dạng, có xử lý ngoại lệ | Tài liệu 05 mục 2.3.2 | WBS 5.1.1, 5.2.1 |
| FR-03, FR-04 | D2, D3, D4 | Mục 2 và 3 | Tài liệu 06 mục 2, 5 | WBS 3.2.1, 5.2.1 |
| FR-05, FR-06, FR-07 | D3, D4, D5 | Mục 2: chỉ số mô hình; mục 3: 3 trạng thái | Tài liệu 05; 06 mục 4 | WBS 3.3.3, 5.2.2 |
| FR-08 | D4 | Mục 3: xử lý trang không phản hồi | Tài liệu 05 mục 2.3.2 | WBS 5.2.1 |
| FR-10, FR-12 | D5 | Mục 3: giao diện rõ ràng, dễ dùng | Tài liệu 05 | WBS 5.2.1 |
| FR-11, FR-13 | D4 | Mục 3 | Tài liệu 05 | WBS 5.2.1 |

Ghi chú: số hiệu WBS kiểm thử chỉ là gợi ý theo tên gói; Minh (Dev/AI) và Hùng (QA/PMO) xác nhận khi lập kế hoạch kiểm thử.

## 8. Đối chiếu tiêu chí nghiệm thu của Issue #13

| Tiêu chí | Đáp ứng ở | Trạng thái |
|---|---|---|
| Mô tả việc tiếp nhận, kiểm tra URL và trả kết quả dự đoán | Mục 4 (UC-01, UC-02), FR-01 đến FR-07 | Đã có bản nháp |
| Quy định xử lý đầu vào sai và website không truy cập được; không bao gồm hành vi Out-of-Scope | UC-03, UC-04, FR-02, FR-08, FR-09; mục 6 | Đã có bản nháp |

## 9. Điểm còn mở

| Điểm | Ai chốt | Khi nào |
|---|---|---|
| Độ dài URL tối đa (đề xuất 2.048 ký tự) | Nhóm | Trước WBS 4.2.2 |
| Ngưỡng `low`/`medium`/`high` | Minh (Dev/AI) sau khi đo mô hình | WBS 3.3.3 |
| Có bật đọc trang (`url_and_page`) trong V1.0 hay chỉ `url_only` | Nhóm, sau khi đo mô hình chỉ dùng URL | WBS 3.3.1 |
| Cách xử lý URL thiếu scheme (hiện: từ chối và gợi ý người dùng thêm `https://`) | Nhóm | Trước WBS 4.3.1 |
