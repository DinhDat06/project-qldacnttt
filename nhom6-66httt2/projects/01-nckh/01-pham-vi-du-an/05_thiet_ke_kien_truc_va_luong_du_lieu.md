# 05. Thiết Kế Kiến Trúc Và Luồng Dữ Liệu

## 1. Mục đích và phạm vi

Tài liệu này đặc tả thiết kế nguyên mẫu cho hai gói WBS:

- **2.3.1 — Thiết kế kiến trúc tổng thể:** sơ đồ thành phần, ranh giới và kết nối giữa giao diện, API, xử lý đặc trưng và mô hình.
- **2.3.2 — Thiết kế luồng dữ liệu:** hợp đồng đầu vào/đầu ra, các bước dự đoán và xử lý lỗi/fallback.

Thiết kế bám theo `02_tuyen_bo_pham_vi.md`: Backend REST API dùng FastAPI (D4), giao diện Web demo (D5), mô hình AI (D3), dữ liệu/đặc trưng (D2). Công nghệ frontend cụ thể và thuật toán cuối cùng chưa được chốt trong tài liệu phạm vi nên không bị cố định ở đây.

## 2.3.1. Kiến trúc tổng thể

```mermaid
flowchart LR
    U[Người dùng] --> UI["Web UI — D5<br/>Nhập URL, hiển thị kết quả"]
    UI -->|HTTPS / JSON| API["FastAPI — D4<br/>API contract, giới hạn request"]
    API --> VAL["Kiểm tra & chuẩn hóa URL<br/>http/https, host, độ dài"]
    VAL --> FE["Feature pipeline<br/>URL lexical + host/domain"]
    VAL -. "tùy chọn; chỉ khi policy cho phép" .-> FETCH["Bộ lấy metadata công khai<br/>bounded, passive fetch"]
    FETCH --> FE
    FE --> SCHEMA["Chuẩn hóa feature schema<br/>xử lý feature thiếu"]
    SCHEMA --> MODEL["Model adapter — D3<br/>mô hình đã nạp, phiên bản cố định"]
    MODEL --> FORMAT["Chuẩn hóa kết quả<br/>nhãn, score, signals, warnings"]
    FORMAT -->|JSON| API
    API -->|HTTPS / JSON| UI
    DATA["Dữ liệu & pipeline huấn luyện — D2"] --> MODEL
    DATA --> FE
```

### Ranh giới thành phần

| Thành phần | Trách nhiệm | Không thực hiện |
| --- | --- | --- |
| Web UI (D5) | Nhận một URL, gọi API và trình bày nhãn, mức rủi ro, cảnh báo. | Không chứa model hoặc tự truy cập website đích. |
| FastAPI (D4) | Kiểm tra schema request, điều phối pipeline, áp dụng giới hạn request và trả lỗi theo hợp đồng. | Không coi URL đầu vào là an toàn chỉ vì request hợp lệ. |
| URL validator | Chuẩn hóa URL; chỉ chấp nhận scheme HTTP/HTTPS; từ chối host/địa chỉ không hợp lệ. | Không truy cập URL trong bước kiểm tra cú pháp. |
| Feature pipeline | Tạo cùng một schema đặc trưng cho huấn luyện và suy luận; giữ dấu hiệu thiếu dữ liệu. | Không thực thi JavaScript, gửi form, đăng nhập hoặc tải tệp từ trang. |
| Passive fetch (tùy chọn) | Đọc metadata/HTML công khai trong giới hạn cấu hình để bổ sung đặc trưng. | Không truy cập địa chỉ nội bộ/đặc biệt; không theo redirect ngoài policy; không vượt CAPTCHA hoặc kiểm soát truy cập. |
| Model adapter (D3) | Nạp phiên bản model đã xác định, kiểm tra schema và trả dự đoán/xác suất. | Không tự đổi model hoặc ánh xạ nhãn khi artifact không tương thích. |

### Ràng buộc an toàn cho việc lấy metadata

Mọi truy cập mạng từ server tới URL do người dùng cung cấp phải được xem là truy cập ra ngoài không tin cậy. Mặc định ưu tiên phân tích URL; chỉ bật passive fetch sau khi có cấu hình bảo vệ egress. Nếu bật, phải:

- Chỉ dùng HTTP/HTTPS, xác minh TLS, đặt timeout và giới hạn số redirect, kích thước response và tần suất.
- Chặn loopback, private, link-local, multicast, reserved và địa chỉ nội bộ; kiểm tra địa chỉ sau DNS resolution và trên từng redirect, đồng thời giới hạn outbound ở tầng mạng.
- Không gửi thông tin xác thực, không tương tác, không gửi form, không chạy script và không tải tệp.
- Tôn trọng `robots.txt` và các giới hạn pháp lý/nguồn lực đã nêu trong phạm vi dự án.
- Nếu không thể áp dụng các kiểm soát trên, tắt passive fetch và trả kết quả dựa trên feature URL nếu model hỗ trợ chế độ đó.

## 2.3.2. Luồng dữ liệu và hợp đồng API

### Luồng dự đoán

```mermaid
sequenceDiagram
    actor User as Người dùng
    participant UI as Web UI
    participant API as FastAPI
    participant V as URL validator
    participant F as Feature pipeline
    participant W as Passive fetch (tùy chọn)
    participant M as Model adapter

    User->>UI: Nhập URL và chọn Kiểm tra
    UI->>API: POST /api/v1/predictions {url}
    API->>V: Kiểm tra schema, scheme, host, độ dài
    alt URL không hợp lệ
        V-->>API: Lỗi validation
        API-->>UI: 400 invalid_url
    else URL hợp lệ
        V-->>F: URL đã chuẩn hóa
        F->>F: Trích xuất lexical/host features
        opt Passive fetch được bật và policy cho phép
            F->>W: Đọc metadata/HTML công khai có giới hạn
            alt Website truy cập được
                W-->>F: Metadata đã lọc
            else Timeout / bị chặn / lỗi upstream
                W-->>F: Lỗi có phân loại
                Note over F: Giữ feature URL; đánh dấu feature trang bị thiếu
            end
        end
        F->>M: Feature vector theo đúng schema model
        M-->>F: Nhãn và xác suất
        F-->>API: Dự đoán, chế độ phân tích, cảnh báo
        API-->>UI: 200 prediction response
        UI-->>User: Nhãn, risk score và giới hạn kết quả
    end
```

### Request

`POST /api/v1/predictions`

```json
{
  "url": "https://example.org"
}
```

- `url`: chuỗi URL đơn lẻ; không nhận credential nhúng trong URL.
- Chỉ nhận scheme `http` hoặc `https`; URL rỗng, quá dài, sai cú pháp hoặc thiếu host bị từ chối trước khi truy cập mạng.
- Hỗ trợ danh sách URL là ngoài hợp đồng của endpoint này; nếu cần sẽ thiết kế endpoint riêng và giới hạn số lượng.

### Response thành công

```json
{
  "request_id": "req_<server-generated-id>",
  "prediction": "Legitimate",
  "risk_score": 12.4,
  "risk_level": "low",
  "confidence": 0.876,
  "analysis_mode": "url_and_page",
  "signals": [
    {
      "code": "url_length",
      "summary": "Độ dài URL nằm trong khoảng thông thường"
    }
  ],
  "warnings": []
}
```

- `prediction`: `Phishing` hoặc `Legitimate`, theo ánh xạ nhãn đã xác nhận với model.
- `risk_score`: điểm rủi ro Phishing trong khoảng `0.0`–`100.0`; không đồng nghĩa với xác suất nếu chưa hiệu chỉnh.
- `confidence`: xác suất/độ tin cậy của model trong khoảng `0.0`–`1.0`, chỉ trả khi model cung cấp giá trị có ý nghĩa.
- `risk_level`: `low`, `medium` hoặc `high`; ngưỡng phân loại phải được cấu hình và kiểm thử cùng model.
- `analysis_mode`: `url_only` hoặc `url_and_page`, để UI thể hiện phạm vi dữ liệu thực sự được phân tích.
- `signals` chỉ chứa mã và giải thích ngắn được phép hiển thị; không đưa nội dung HTML thô hoặc dữ liệu nhạy cảm vào response.
- Kết quả là cảnh báo hỗ trợ người dùng, không bảo đảm website an toàn.

### Lỗi và fallback

Lỗi dùng cùng cấu trúc JSON để UI xử lý nhất quán:

```json
{
  "request_id": "req_<server-generated-id>",
  "error": {
    "code": "invalid_url",
    "message": "URL không hợp lệ hoặc không được hỗ trợ."
  }
}
```

| Tình huống | HTTP | `error.code` / cách xử lý |
| --- | ---: | --- |
| Thiếu URL, sai cú pháp, scheme không hỗ trợ hoặc host không hợp lệ | 400 | `invalid_url`; không thực hiện network request. |
| Request vượt giới hạn kích thước | 413 | `request_too_large`; không xử lý payload. |
| Vượt giới hạn tần suất | 429 | `rate_limited`; có thể trả `Retry-After`. |
| Website timeout, DNS/TLS lỗi, bị policy chặn hoặc upstream không truy cập | 200 nếu model hỗ trợ URL-only; ngược lại 503 | Khi fallback được hỗ trợ, trả dự đoán `analysis_mode: "url_only"` cùng `warnings: ["page_unavailable"]`. Nếu model không hỗ trợ schema thiếu feature, trả `analysis_unavailable`; không tạo dự đoán giả. |
| Model chưa sẵn sàng hoặc schema không tương thích | 503 | `model_unavailable`; ghi log lỗi nội bộ có request ID, không trả stack trace. |
| Lỗi không dự kiến | 500 | `internal_error`; không làm lộ chi tiết nội bộ. |

Feature không thu thập được phải được biểu diễn bằng missing value/mask theo schema model đã huấn luyện. Nếu pipeline/model không hỗ trợ việc này, fallback không được phép chạy và hệ thống phải trả lỗi có cấu trúc.

### Lưu vết và dữ liệu

- Mỗi request có `request_id`; log vận hành chỉ ghi metadata tối thiểu cần chẩn đoán.
- Không ghi toàn bộ query string, credential hoặc nội dung trang vào log; không lưu URL người dùng lâu hơn thời hạn cần thiết cho vận hành/đánh giá.
- Không ghi dữ liệu suy đoán thành sự thật nếu model hoặc nguồn upstream không cung cấp.

## 3. Đối chiếu tiêu chí nghiệm thu

| Gói WBS | Tiêu chí | Đáp ứng trong tài liệu |
| --- | --- | --- |
| 2.3.1 | Thể hiện đầu vào, tiền xử lý, model, API và Web UI. | Sơ đồ kiến trúc và bảng ranh giới thành phần tại mục 2.3.1. |
| 2.3.1 | Mô tả ranh giới và luồng giữa các thành phần. | Các mũi tên trong sơ đồ, trách nhiệm/giới hạn từng khối và sơ đồ sequence. |
| 2.3.2 | Quy định URL đầu vào, nhãn và thông tin tin cậy. | Hợp đồng request/response tại mục 2.3.2. |
| 2.3.2 | Định nghĩa lỗi đầu vào, timeout và fallback. | Bảng lỗi; fallback chỉ thực hiện khi model hỗ trợ schema feature thiếu. |

**Điểm cần xác nhận khi triển khai:** ngưỡng `risk_level`, model/feature schema cuối cùng, thời hạn lưu log, giới hạn timeout/kích thước cụ thể và framework của Web UI. Các giá trị này cần được thống nhất trước khi triển khai; tài liệu không tự đặt baseline mới.
