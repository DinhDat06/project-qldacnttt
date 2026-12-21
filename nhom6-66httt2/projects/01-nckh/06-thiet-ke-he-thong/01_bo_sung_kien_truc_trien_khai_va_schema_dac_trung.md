# 01. Bổ sung kiến trúc: triển khai, công nghệ và schema đặc trưng (WBS 2.3.1, Issue #15)

> **Người phụ trách:** `SonKhuat080706` (BA). **Trạng thái:** bản nháp ngày 21/12/2026, chờ nhóm rà soát.
> **Quan hệ với tài liệu có sẵn:** sơ đồ kiến trúc tổng thể, ranh giới thành phần, luồng dự đoán và hợp đồng API đã có tại [`01-pham-vi-du-an/05_thiet_ke_kien_truc_va_luong_du_lieu.md`](../01-pham-vi-du-an/05_thiet_ke_kien_truc_va_luong_du_lieu.md) và đã đáp ứng hai tiêu chí nghiệm thu của Issue #15. Tài liệu này **không thay thế** mà bổ sung những phần tài liệu đó cố tình để ngỏ: công nghệ đã chọn, hai chế độ chạy (huấn luyện và phục vụ), cấu trúc thư mục mã nguồn, hợp đồng tệp mô hình và phân loại cột dữ liệu PhiUSIIL.
> **Phụ thuộc chưa xong:** Issue #12 (chọn thuật toán), #13 (yêu cầu chức năng) và #14 (yêu cầu phi chức năng) vẫn đang mở; các giả định ở mục 7 phải được rà lại khi ba Issue này hoàn tất.

## 1. Công nghệ đã thống nhất cho baseline

Theo mục 5.4 của [`03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md`](../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md) (nhóm đã thống nhất ngày 21/12/2026):

| Thành phần kiến trúc | Công nghệ | Ghi chú |
|---|---|---|
| Dữ liệu (D2) | PhiUSIIL (UCI), đã tải và kiểm tra | 235.795 dòng; khử 425 URL trùng trước khi chia dữ liệu |
| Mô hình (D3) | Scikit-learn chạy CPU: Logistic Regression (mốc so sánh), Random Forest, LightGBM hoặc XGBoost | Chọn theo F1 và FPR; thuật toán cuối cùng chốt ở Issue #12 và WBS 3.3.x |
| Backend API (D4) | FastAPI + Uvicorn | Chạy `localhost`, không VPS |
| Giao diện (D5) | HTML/CSS/JS thuần, FastAPI phục vụ tệp tĩnh | Swagger UI là phương án dự phòng |
| Môi trường | Python ≥ 3.10 (ưu tiên 3.11), Pandas, Scikit-learn, BeautifulSoup, joblib, pytest | Ghim phiên bản trong `requirements.txt` (WBS 4.1.1) |

## 2. Hai chế độ chạy: huấn luyện ngoại tuyến và phục vụ trực tuyến

Kiến trúc có hai luồng độc lập, chỉ gặp nhau ở **tệp mô hình** và **danh sách đặc trưng**. Tách như vậy để API không phụ thuộc dữ liệu huấn luyện và để cùng một hàm tính đặc trưng được dùng ở cả hai chế độ (tránh lệch giữa huấn luyện và suy luận).

```mermaid
flowchart LR
  subgraph OFF["Ngoại tuyến: huấn luyện (D2, D3)"]
    CSV["PhiUSIIL data.csv<br/>(SHA-256 đã ghi)"] --> CLEAN["Làm sạch, khử trùng<br/>chia train/valid/test"]
    CLEAN --> FEXT["Hàm tính đặc trưng<br/>features.py"]
    FEXT --> TRAIN["Huấn luyện và đánh giá<br/>Scikit-learn"]
    TRAIN --> ART["Tệp mô hình + metadata<br/>model.joblib, model_meta.json"]
  end
  subgraph ON["Trực tuyến: phục vụ (D4, D5)"]
    UI["Web UI (D5)"] -->|JSON| API["FastAPI (D4)"]
    API --> VAL["Kiểm tra và chuẩn hóa URL"]
    VAL --> FEXT2["Hàm tính đặc trưng<br/>features.py (dùng chung)"]
    FEXT2 --> PRED["Nạp model, dự đoán"]
    PRED --> API
  end
  ART --> PRED
  FEXT -. "cùng một mã nguồn" .- FEXT2
```

Ràng buộc kiến trúc rút ra:

1. **Một hàm tính đặc trưng dùng chung** cho huấn luyện và API (`features.py`). Không viết lại ở hai nơi.
2. **API chỉ đọc tệp mô hình đã đóng gói**, không đọc `data.csv`. Dữ liệu thô không nằm trong repo (GitHub chặn tệp lớn hơn 100 MB và nhóm quy ước chỉ commit mã và mô tả nguồn).
3. **Mô hình có phiên bản.** API từ chối nạp nếu danh sách đặc trưng trong `model_meta.json` không khớp bản `features.py` hiện tại (khớp với trạng thái `model_unavailable` ở tài liệu 05).

## 3. Cấu trúc thư mục mã nguồn đề xuất

Theo gợi ý của `README.md` (thư mục `src/`), đặt trong nhánh của nhóm khi bắt đầu WBS 4.1.1:

```text
src/
├── data/            # script tải, kiểm tra, làm sạch, chia dữ liệu (không commit dữ liệu thô)
├── features/        # features.py: hàm tính đặc trưng dùng chung
├── training/        # huấn luyện, đánh giá, xuất model.joblib và model_meta.json
├── api/             # FastAPI: main.py, schemas, validator, model adapter
├── web/             # HTML/CSS/JS tĩnh cho D5
├── tests/           # pytest: validator, features, API contract, lỗi/fallback
├── models/          # đầu ra huấn luyện (không commit nếu lớn)
└── requirements.txt # phiên bản ghim
```

## 4. Hợp đồng tệp mô hình

`model_meta.json` đi kèm `model.joblib`, tối thiểu gồm:

| Trường | Ý nghĩa |
|---|---|
| `model_version`, `trained_at` | Phiên bản và thời điểm huấn luyện |
| `algorithm`, `hyperparameters` | Thuật toán và tham số đã chọn |
| `feature_names` | Danh sách đặc trưng theo đúng thứ tự đầu vào |
| `analysis_mode` | `url_only` hoặc `url_and_page` (khớp trường cùng tên trong API) |
| `label_mapping` | Ánh xạ nhãn số sang `Phishing`/`Legitimate`. Nhóm đang ghi `1` = hợp pháp, `0` = phishing; UCI không mô tả giá trị này nên phải xác nhận bằng bài báo gốc trước khi cố định |
| `dataset_sha256` | Mã băm `data.csv` dùng để huấn luyện (hiện là `a236549c…06d1c6`) |
| `thresholds` | Ngưỡng cho `risk_level` (`low`, `medium`, `high`), được kiểm thử cùng mô hình |
| `metrics` | Chỉ số trên tập kiểm thử độc lập (điền sau khi đo ở WBS 3.3.x) |

## 5. Phân loại cột PhiUSIIL theo khả năng tính khi chạy API

File `data.csv` có 56 cột. Dựa trên tên cột và dữ liệu thật đã tải, tôi chia thành ba nhóm. Đây là **phân loại dự kiến theo tên cột**, chưa đối chiếu định nghĩa trong bài báo gốc; việc xác nhận từng cột được giao cho WBS 3.2.1.

| Nhóm | Số cột | Cột | Cách lấy lúc chạy API |
|---|---:|---|---|
| Định danh và nhãn (không dùng làm đặc trưng) | 4 | `FILENAME`, `URL`, `Domain`, `label` | `FILENAME` bỏ qua theo ghi chú của UCI; `label` là mục tiêu |
| **Nhóm A: đặc trưng từ chuỗi URL** | 23 | `URLLength`, `DomainLength`, `IsDomainIP`, `TLD`, `URLSimilarityIndex`, `CharContinuationRate`, `TLDLegitimateProb`, `URLCharProb`, `TLDLength`, `NoOfSubDomain`, `HasObfuscation`, `NoOfObfuscatedChar`, `ObfuscationRatio`, `NoOfLettersInURL`, `LetterRatioInURL`, `NoOfDegitsInURL`, `DegitRatioInURL`, `NoOfEqualsInURL`, `NoOfQMarkInURL`, `NoOfAmpersandInURL`, `NoOfOtherSpecialCharsInURL`, `SpacialCharRatioInURL`, `IsHTTPS` | Tính trực tiếp từ chuỗi URL, không cần mạng |
| **Nhóm B: đặc trưng từ nội dung trang** | 29 | `LineOfCode`, `LargestLineLength`, `HasTitle`, `Title`, `DomainTitleMatchScore`, `URLTitleMatchScore`, `HasFavicon`, `Robots`, `IsResponsive`, `NoOfURLRedirect`, `NoOfSelfRedirect`, `HasDescription`, `NoOfPopup`, `NoOfiFrame`, `HasExternalFormSubmit`, `HasSocialNet`, `HasSubmitButton`, `HasHiddenFields`, `HasPasswordField`, `Bank`, `Pay`, `Crypto`, `HasCopyrightInfo`, `NoOfImage`, `NoOfCSS`, `NoOfJS`, `NoOfSelfRef`, `NoOfEmptyRef`, `NoOfExternalRef` | Cần tải trang (passive fetch ở tài liệu 05); chậm, rủi ro an toàn |

Hệ quả cho kiến trúc:

1. **Nhóm A là cơ sở của chế độ `url_only`** (mặc định). Trong 23 cột này, **4 cột cần kiểm tra kỹ** vì UCI mô tả chúng là đặc trưng dẫn xuất: `URLSimilarityIndex`, `CharContinuationRate`, `TLDLegitimateProb`, `URLCharProb`. Nếu định nghĩa cần bảng tham chiếu hoặc thống kê rút từ chính tập huấn luyện thì phải lưu bảng đó cùng mô hình (thêm vào `model_meta.json` hoặc tệp đi kèm) để API tính lại được; nếu không tái tạo được thì loại cột khỏi mô hình `url_only`.
2. **Nhóm B chỉ dùng cho chế độ `url_and_page`** và chỉ khi bật passive fetch theo đúng ràng buộc an toàn ở tài liệu 05. Nếu tải trang thất bại, API hạ về `url_only` (cần mô hình `url_only` huấn luyện riêng, không thể chỉ để trống các cột nhóm B).
3. **Cần huấn luyện tối thiểu hai mô hình:** mô hình chỉ dùng nhóm A (mặc định, nhanh) và, nếu còn thời gian, mô hình dùng cả A và B. Tài liệu 05 đã yêu cầu fallback chỉ chạy khi mô hình hỗ trợ schema thiếu đặc trưng; cách đơn giản và an toàn nhất là hai mô hình riêng.
4. **Chưa có số đo.** Tôi chưa huấn luyện mô hình nào, nên chưa biết mô hình chỉ dùng nhóm A đạt Accuracy, F1, FPR bao nhiêu so với chỉ tiêu. Đây là rủi ro cần đo sớm ở WBS 3.3.1: nếu nhóm A không đủ tốt thì phải cân nhắc lại việc bật `url_and_page` làm mặc định.

## 6. Liên hệ với yêu cầu phi chức năng

Mục tiêu SMART trong `01_tong_quan_va_muc_tieu.md` nêu thời gian phản hồi trung bình cho mỗi lượt kiểm tra URL dưới 2 giây. Thiết kế `url_only` không gọi mạng nên phù hợp với mục tiêu này; chế độ `url_and_page` phụ thuộc thời gian tải trang bên ngoài nên có thể vượt mục tiêu và cần timeout cấu hình (đã có trong tài liệu 05). Con số thực tế chỉ có sau khi đo ở WBS 5.x. Các yêu cầu phi chức năng đầy đủ do Issue #14 quyết định.

## 7. Giả định cần rà lại và việc còn mở

| Mục | Giả định hiện tại | Khi nào rà lại |
|---|---|---|
| Thuật toán | Random Forest và LightGBM/XGBoost trên CPU | Khi Issue #12 xong |
| Yêu cầu chức năng | Một endpoint `POST /api/v1/predictions` nhận một URL (theo tài liệu 05) | Khi Issue #13 xong |
| Yêu cầu phi chức năng | Phản hồi dưới 2 giây ở chế độ `url_only`; localhost; không lưu URL lâu | Khi Issue #14 xong |
| Ý nghĩa nhãn | `1` = hợp pháp, `0` = phishing | Trước khi huấn luyện (WBS 3.3.1) |
| Chỉ tiêu mô hình | Hai tài liệu TH1 đang ghi khác nhau (95%/0.94 và 92%/90%/FPR ≤ 5%) | Nhóm thống nhất trước WBS 3.3.x |
| Cột dẫn xuất của PhiUSIIL | Cần kiểm định nghĩa 4 cột ở mục 5 | WBS 3.2.1 |

## 8. Đối chiếu tiêu chí nghiệm thu của Issue #15

| Tiêu chí | Đáp ứng ở | Ghi chú |
|---|---|---|
| Thể hiện đầu vào, tiền xử lý, mô hình, API và Web UI | Tài liệu 05 mục 2.3.1 (sơ đồ tổng thể) và mục 2 của tài liệu này (hai chế độ chạy) | Đã có |
| Mô tả ranh giới và luồng giữa các thành phần | Tài liệu 05 (bảng ranh giới, sequence) và mục 2, 3, 4 của tài liệu này | Đã có |
