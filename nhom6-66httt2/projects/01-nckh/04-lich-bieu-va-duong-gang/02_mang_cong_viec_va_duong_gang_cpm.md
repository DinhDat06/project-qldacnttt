# 02. Mạng công việc PDM và Đường găng CPM

## 0. Cơ sở và quy ước

- **Dự án:** Ứng dụng AI phát hiện URL và website lừa đảo (Phishing) — nhóm `nhom6-66httt2`, lớp QLDACNTT-66HTTT2.
- **Phạm vi:** 100% **38 gói WBS cấp 3** In-Scope (`1.1.1` → `6.2.2`), không thêm/xóa gói nào. Issue #4 là CR-01 (đã bị từ chối) nên không thuộc mạng.
- **Đầu vào:** Effort E, σ và người phụ trách (R) lấy từ PERT TH3 sau cân bằng tải; Duration D và quan hệ phụ thuộc lấy từ tệp `01_quan_he_phu_thuoc_va_thoi_luong.md`.
- **Quy ước thời điểm:** ngày 0 = **Thứ Ba 01/12/2026**. Gói có ES, EF (đơn vị ngày lịch từ ngày 0) thì **Start Date = ngày 0 + ES**, **Target Date = ngày 0 + EF − 1**.
- **Quỹ giờ:** 16 giờ rảnh/tuần × Focus Factor 0.75 = 12 giờ hữu dụng/người/tuần; gói nhiều người phụ trách dùng tổng quỹ. Tuần Tết (01–07/02/2027, tương ứng ngày 62–68 kể từ ngày 0) giả định còn 50% quỹ giờ và đã được đưa vào Duration (xem tệp 01).
- **Hạn chót:** theo **CR-02 (đề xuất, chờ duyệt)**: `T_mục tiêu = 156 ngày` tính từ ngày 0 (hạn **05/05/2027**). Hạn gốc của học phần là 14/02/2027 (76 ngày tính từ 01/12/2026) chỉ nhắc để so sánh.
- **Giới hạn:** CPM chỉ xét ràng buộc logic và quỹ giờ của từng gói; **chưa cân bằng tải (Resource Leveling)** giữa các gói chạy song song cùng một người.

## 9.1. Bảng tính CPM đầy đủ (38 gói WBS cấp 3)

### Phương pháp tính

- **Duyệt xuôi:** `EF = ES + D`. Gói đầu `ES = 0`. Với nhiều tiền nhiệm: FS `ES_j = max(EF_i + Lag)`; SS `ES_j ≥ ES_i + Lag`; FF `EF_j ≥ EF_i + Lag` (tức `ES_j ≥ EF_i + Lag − D_j`). `T_dự án = max(EF)`.
- **Duyệt ngược:** `LF = T_dự án` cho gói cuối; `LS = LF − D`. FS `LF_i = min(LS_j − Lag)`; SS `LF_i = min(LS_j − Lag + D_i)`; FF `LF_i = min(LF_j − Lag)`.
- **Dự trữ:** `TF = LS − ES = LF − EF`; `FF_i = min(ES_j − Lag − EF_i)` (FS), có chặn `0 ≤ FF ≤ TF`. Đường găng là chuỗi liên tục các gói `TF = 0`.
- **Kiểm chứng:** toàn bộ bảng dưới đây được tính bằng chương trình rồi kiểm lại bằng một bộ kiểm tra độc lập (mọi ràng buộc xuôi thỏa, `EF = ES + D`, `TF = LS − ES = LF − EF`, `FF ≤ TF`, chuỗi găng liên tục từ `1.1.1` đến `6.2.2` và tổng `D` trên chuỗi bằng `T_dự án`).

### Tính tay minh họa (3 gói)

- **`1.1.1` (gói khởi đầu):** `D = ⌈3.17 / 12 × 7⌉ = ⌈1.85⌉ = 2`. Không có tiền nhiệm nên `ES = 0`, `EF = 0 + 2 = 2`. Duyệt ngược: kế tiếp găng gần nhất là `2.1.1` có `LS = 2`, nên `LF = 2`, `LS = 2 − 2 = 0`; `TF = 0 − 0 = 0` ⇒ găng.
- **`4.3.1` (gói chạm Tuần Tết, 1 người, E = 12.67 giờ):** tiền nhiệm `4.2.2(FS)` có `EF = 60` ⇒ `ES = 60` (ngày 30/01/2027). Nếu quỹ giờ đều thì `D = ⌈12.67/12×7⌉ = 8`, nhưng gói chạy qua Tuần Tết (ngày 62–68, còn 50% quỹ giờ) ⇒ `D = 11` ngày. `EF = 60 + 11 = 71`. Duyệt ngược: kế tiếp `4.3.2(FS)` có `LS = 71` ⇒ `LF = 71`, `LS = 60`; `TF = 60 − 60 = 0` ⇒ găng.
- **`6.2.2` (gói cuối, 2 người, E = 8.33 giờ):** `D = ⌈8.33/24×7⌉ = ⌈2.43⌉ = 3`. Có 4 tiền nhiệm (`6.1.1`, `6.1.2`, `6.2.1`, `1.3.3`, đều FS) ⇒ `ES = max(EF) = 97` (do `6.1.1` quyết định, `EF = 97`), `EF = 97 + 3 = 100 = T_dự án`. Gói cuối nên `LF = 100`, `LS = 97`, `TF = 0`; `FF = 0` vì không còn gói kế tiếp.

### Bảng CPM (sắp theo mã WBS)

| Mã WBS | Duration D (ngày) | Predecessors | ES | EF | LS | LF | Total Float (TF) | Free Float (FF) | Găng (TF = 0)? |
|---|---:|---|---:|---:|---:|---:|---:|---:|:---:|
| 1.1.1 | 2 | — | 0 | 2 | 0 | 2 | 0 | 0 | **Có** |
| 1.1.2 | 4 | 1.1.1(FS) | 2 | 6 | 66 | 70 | 64 | 0 | Không |
| 1.1.3 | 2 | 1.1.1(FS) | 2 | 4 | 42 | 44 | 40 | 11 | Không |
| 1.2.1 | 4 | 1.1.1(FS), 1.1.2(FS) | 6 | 10 | 70 | 74 | 64 | 0 | Không |
| 1.2.2 | 8 | 1.2.1(FS) | 10 | 18 | 74 | 82 | 64 | 0 | Không |
| 1.2.3 | 5 | 1.2.1(FS), 1.2.2(FS) | 18 | 23 | 82 | 87 | 64 | 0 | Không |
| 1.3.1 | 5 | 1.2.2(FS) | 18 | 23 | 84 | 89 | 66 | 0 | Không |
| 1.3.2 | 4 | 1.3.1(FS) | 23 | 27 | 89 | 93 | 66 | 66 | Không |
| 1.3.3 | 8 | 1.2.3(FS+2d), 1.3.1(FS) | 25 | 33 | 89 | 97 | 64 | 64 | Không |
| 2.1.1 | 8 | 1.1.1(FS) | 2 | 10 | 2 | 10 | 0 | 0 | **Có** |
| 2.1.2 | 6 | 2.1.1(FS) | 10 | 16 | 43 | 49 | 33 | 4 | Không |
| 2.2.1 | 5 | 2.1.1(FS) | 10 | 15 | 39 | 44 | 29 | 0 | Không |
| 2.2.2 | 5 | 2.2.1(FS), 1.1.3(FS) | 15 | 20 | 44 | 49 | 29 | 0 | Không |
| 2.3.1 | 6 | 2.1.2(FS), 2.2.1(FS), 2.2.2(FS) | 20 | 26 | 49 | 55 | 29 | 0 | Không |
| 2.3.2 | 5 | 2.3.1(FS) | 26 | 31 | 55 | 60 | 29 | 0 | Không |
| 3.1.1 | 6 | 2.1.1(FS) | 10 | 16 | 10 | 16 | 0 | 0 | **Có** |
| 3.1.2 | 6 | 3.1.1(FS) | 16 | 22 | 16 | 22 | 0 | 0 | **Có** |
| 3.2.1 | 8 | 3.1.2(FS) | 22 | 30 | 22 | 30 | 0 | 0 | **Có** |
| 3.2.2 | 8 | 2.3.2(FS), 3.1.2(FS) | 31 | 39 | 63 | 71 | 32 | 32 | Không |
| 3.3.1 | 8 | 3.1.2(FS), 3.2.1(FS) | 30 | 38 | 30 | 38 | 0 | 0 | **Có** |
| 3.3.2 | 8 | 3.3.1(FS) | 38 | 46 | 38 | 46 | 0 | 0 | **Có** |
| 3.3.3 | 6 | 3.3.2(FS) | 46 | 52 | 46 | 52 | 0 | 0 | **Có** |
| 4.1.1 | 4 | 1.1.1(FS) | 2 | 6 | 38 | 42 | 36 | 0 | Không |
| 4.1.2 | 3 | 4.1.1(FS) | 6 | 9 | 42 | 45 | 36 | 21 | Không |
| 4.2.1 | 7 | 4.1.2(FS), 3.2.1(FS) | 30 | 37 | 45 | 52 | 15 | 15 | Không |
| 4.2.2 | 8 | 4.2.1(FS), 3.3.3(FS) | 52 | 60 | 52 | 60 | 0 | 0 | **Có** |
| 4.3.1 | 11 | 2.3.2(FS), 4.2.2(FS) | 60 | 71 | 60 | 71 | 0 | 0 | **Có** |
| 4.3.2 | 6 | 4.2.2(FS), 4.3.1(FS), 3.2.2(FS) | 71 | 77 | 71 | 77 | 0 | 0 | **Có** |
| 5.1.1 | 5 | 2.2.2(FS) | 20 | 25 | 69 | 74 | 49 | 0 | Không |
| 5.1.2 | 3 | 5.1.1(FS) | 25 | 28 | 74 | 77 | 49 | 49 | Không |
| 5.2.1 | 4 | 5.1.2(FS), 4.3.2(FS) | 77 | 81 | 79 | 83 | 2 | 2 | Không |
| 5.2.2 | 6 | 4.3.2(FS), 3.3.3(FS), 5.1.2(FS) | 77 | 83 | 77 | 83 | 0 | 0 | **Có** |
| 5.3.1 | 4 | 5.2.1(FS), 5.2.2(FS) | 83 | 87 | 83 | 87 | 0 | 0 | **Có** |
| 5.3.2 | 6 | 5.3.1(FS) | 87 | 93 | 87 | 93 | 0 | 0 | **Có** |
| 6.1.1 | 4 | 5.3.2(FS), 1.3.2(FS) | 93 | 97 | 93 | 97 | 0 | 0 | **Có** |
| 6.1.2 | 3 | 4.3.2(FF), 4.1.1(FS) | 74 | 77 | 94 | 97 | 20 | 9 | Không |
| 6.2.1 | 3 | 5.2.2(FS), 6.1.2(SS) | 83 | 86 | 94 | 97 | 11 | 11 | Không |
| 6.2.2 | 3 | 6.1.1(FS), 6.1.2(FS), 6.2.1(FS), 1.3.3(FS) | 97 | 100 | 97 | 100 | 0 | 0 | **Có** |

Quy ước Predecessors: `(FS)` kết thúc–bắt đầu, `(SS)` bắt đầu–bắt đầu, `(FF)` kết thúc–kết thúc, `+Nd` là Lag. Tổng **38/38** gói; **16 gói găng**; `T_dự án = 100` ngày, tức gói cuối kết thúc ngày **10/03/2027**.

### Lịch ngày tương ứng (Start Date / Target Date)

| Mã WBS | Start Date | Target Date | Mã WBS | Start Date | Target Date |
|---|---|---|---|---|---|
| 1.1.1 | 01/12/2026 | 02/12/2026 | 3.3.1 | 31/12/2026 | 07/01/2027 |
| 1.1.2 | 03/12/2026 | 06/12/2026 | 3.3.2 | 08/01/2027 | 15/01/2027 |
| 1.1.3 | 03/12/2026 | 04/12/2026 | 3.3.3 | 16/01/2027 | 21/01/2027 |
| 1.2.1 | 07/12/2026 | 10/12/2026 | 4.1.1 | 03/12/2026 | 06/12/2026 |
| 1.2.2 | 11/12/2026 | 18/12/2026 | 4.1.2 | 07/12/2026 | 09/12/2026 |
| 1.2.3 | 19/12/2026 | 23/12/2026 | 4.2.1 | 31/12/2026 | 06/01/2027 |
| 1.3.1 | 19/12/2026 | 23/12/2026 | 4.2.2 | 22/01/2027 | 29/01/2027 |
| 1.3.2 | 24/12/2026 | 27/12/2026 | 4.3.1 | 30/01/2027 | 09/02/2027 |
| 1.3.3 | 26/12/2026 | 02/01/2027 | 4.3.2 | 10/02/2027 | 15/02/2027 |
| 2.1.1 | 03/12/2026 | 10/12/2026 | 5.1.1 | 21/12/2026 | 25/12/2026 |
| 2.1.2 | 11/12/2026 | 16/12/2026 | 5.1.2 | 26/12/2026 | 28/12/2026 |
| 2.2.1 | 11/12/2026 | 15/12/2026 | 5.2.1 | 16/02/2027 | 19/02/2027 |
| 2.2.2 | 16/12/2026 | 20/12/2026 | 5.2.2 | 16/02/2027 | 21/02/2027 |
| 2.3.1 | 21/12/2026 | 26/12/2026 | 5.3.1 | 22/02/2027 | 25/02/2027 |
| 2.3.2 | 27/12/2026 | 31/12/2026 | 5.3.2 | 26/02/2027 | 03/03/2027 |
| 3.1.1 | 11/12/2026 | 16/12/2026 | 6.1.1 | 04/03/2027 | 07/03/2027 |
| 3.1.2 | 17/12/2026 | 22/12/2026 | 6.1.2 | 13/02/2027 | 15/02/2027 |
| 3.2.1 | 23/12/2026 | 30/12/2026 | 6.2.1 | 22/02/2027 | 24/02/2027 |
| 3.2.2 | 01/01/2027 | 08/01/2027 | 6.2.2 | 08/03/2027 | 10/03/2027 |

### Các nhánh gần găng (near-critical, 0 < TF ≤ 5 ngày)

Những gói này chưa găng nhưng chỉ cần trễ vài ngày là trở thành găng; cần canh chừng khi nén tiến độ hoặc khi xảy ra trễ.

| Mã WBS | D | TF | FF | Phụ trách (R) |
|---|---:|---:|---:|---|
| 5.2.1 | 4 | 2 | 2 | DinhDat06+SonKhuat080706 |

Các gói còn lại đều có dự trữ lớn (xem cột TF). Đáng chú ý: nhánh tài liệu/quản lý (`1.2.x`, `1.3.x`, `1.1.2`) có `TF` rất lớn nên không ảnh hưởng đường găng.

## 9.2. Sơ đồ mạng công việc PDM (Mermaid `flowchart LR`)

Nút đỏ và cạnh đỏ đậm là **Đường găng** (TF = 0). Nhãn cạnh chỉ ghi khi không phải FS thuần (SS, FF hoặc có Lag). Mỗi nút ghi `mã WBS` và `D` (ngày).

```mermaid
flowchart LR
  subgraph G1["WBS 1 — Khởi tạo và quản lý dự án"]
    direction LR
    n1_1_1["1.1.1<br/>D=2"]
    n1_1_2["1.1.2<br/>D=4"]
    n1_1_3["1.1.3<br/>D=2"]
    n1_2_1["1.2.1<br/>D=4"]
    n1_2_2["1.2.2<br/>D=8"]
    n1_2_3["1.2.3<br/>D=5"]
    n1_3_1["1.3.1<br/>D=5"]
    n1_3_2["1.3.2<br/>D=4"]
    n1_3_3["1.3.3<br/>D=8"]
  end
  subgraph G2["WBS 2 — Khảo sát, yêu cầu, thiết kế"]
    direction LR
    n2_1_1["2.1.1<br/>D=8"]
    n2_1_2["2.1.2<br/>D=6"]
    n2_2_1["2.2.1<br/>D=5"]
    n2_2_2["2.2.2<br/>D=5"]
    n2_3_1["2.3.1<br/>D=6"]
    n2_3_2["2.3.2<br/>D=5"]
  end
  subgraph G3["WBS 3 — Dữ liệu và mô hình AI"]
    direction LR
    n3_1_1["3.1.1<br/>D=6"]
    n3_1_2["3.1.2<br/>D=6"]
    n3_2_1["3.2.1<br/>D=8"]
    n3_2_2["3.2.2<br/>D=8"]
    n3_3_1["3.3.1<br/>D=8"]
    n3_3_2["3.3.2<br/>D=8"]
    n3_3_3["3.3.3<br/>D=6"]
  end
  subgraph G4["WBS 4 — Môi trường, API, giao diện, tích hợp"]
    direction LR
    n4_1_1["4.1.1<br/>D=4"]
    n4_1_2["4.1.2<br/>D=3"]
    n4_2_1["4.2.1<br/>D=7"]
    n4_2_2["4.2.2<br/>D=8"]
    n4_3_1["4.3.1<br/>D=11"]
    n4_3_2["4.3.2<br/>D=6"]
  end
  subgraph G5["WBS 5 — Kiểm thử và đánh giá"]
    direction LR
    n5_1_1["5.1.1<br/>D=5"]
    n5_1_2["5.1.2<br/>D=3"]
    n5_2_1["5.2.1<br/>D=4"]
    n5_2_2["5.2.2<br/>D=6"]
    n5_3_1["5.3.1<br/>D=4"]
    n5_3_2["5.3.2<br/>D=6"]
  end
  subgraph G6["WBS 6 — Tài liệu, trình diễn, bàn giao"]
    direction LR
    n6_1_1["6.1.1<br/>D=4"]
    n6_1_2["6.1.2<br/>D=3"]
    n6_2_1["6.2.1<br/>D=3"]
    n6_2_2["6.2.2<br/>D=3"]
  end
  n1_1_1 --> n1_1_2
  n1_1_1 --> n1_1_3
  n1_1_1 --> n1_2_1
  n1_1_2 --> n1_2_1
  n1_2_1 --> n1_2_2
  n1_2_1 --> n1_2_3
  n1_2_2 --> n1_2_3
  n1_2_2 --> n1_3_1
  n1_3_1 --> n1_3_2
  n1_2_3 -->|FS+2d| n1_3_3
  n1_3_1 --> n1_3_3
  n1_1_1 --> n2_1_1
  n2_1_1 --> n2_1_2
  n2_1_1 --> n2_2_1
  n2_2_1 --> n2_2_2
  n1_1_3 --> n2_2_2
  n2_1_2 --> n2_3_1
  n2_2_1 --> n2_3_1
  n2_2_2 --> n2_3_1
  n2_3_1 --> n2_3_2
  n2_1_1 --> n3_1_1
  n3_1_1 --> n3_1_2
  n3_1_2 --> n3_2_1
  n2_3_2 --> n3_2_2
  n3_1_2 --> n3_2_2
  n3_1_2 --> n3_3_1
  n3_2_1 --> n3_3_1
  n3_3_1 --> n3_3_2
  n3_3_2 --> n3_3_3
  n1_1_1 --> n4_1_1
  n4_1_1 --> n4_1_2
  n4_1_2 --> n4_2_1
  n3_2_1 --> n4_2_1
  n4_2_1 --> n4_2_2
  n3_3_3 --> n4_2_2
  n2_3_2 --> n4_3_1
  n4_2_2 --> n4_3_1
  n4_2_2 --> n4_3_2
  n4_3_1 --> n4_3_2
  n3_2_2 --> n4_3_2
  n2_2_2 --> n5_1_1
  n5_1_1 --> n5_1_2
  n5_1_2 --> n5_2_1
  n4_3_2 --> n5_2_1
  n4_3_2 --> n5_2_2
  n3_3_3 --> n5_2_2
  n5_1_2 --> n5_2_2
  n5_2_1 --> n5_3_1
  n5_2_2 --> n5_3_1
  n5_3_1 --> n5_3_2
  n5_3_2 --> n6_1_1
  n1_3_2 --> n6_1_1
  n4_3_2 -->|FF| n6_1_2
  n4_1_1 --> n6_1_2
  n5_2_2 --> n6_2_1
  n6_1_2 -->|SS| n6_2_1
  n6_1_1 --> n6_2_2
  n6_1_2 --> n6_2_2
  n6_2_1 --> n6_2_2
  n1_3_3 --> n6_2_2
  classDef crit fill:#B60205,color:#ffffff,stroke:#7a0000,stroke-width:2px
  classDef norm fill:#e8f0fe,color:#1a1a1a,stroke:#6b8cce
  class n1_1_1,n2_1_1,n3_1_1,n3_1_2,n3_2_1,n3_3_1,n3_3_2,n3_3_3,n4_2_2,n4_3_1,n4_3_2,n5_2_2,n5_3_1,n5_3_2,n6_1_1,n6_2_2 crit
  class n1_1_2,n1_1_3,n1_2_1,n1_2_2,n1_2_3,n1_3_1,n1_3_2,n1_3_3,n2_1_2,n2_2_1,n2_2_2,n2_3_1,n2_3_2,n3_2_2,n4_1_1,n4_1_2,n4_2_1,n5_1_1,n5_1_2,n5_2_1,n6_1_2,n6_2_1 norm
  linkStyle 11,20,21,22,26,27,28,34,36,38,44,48,49,50,56 stroke:#B60205,stroke-width:3px
```

**Chuỗi Đường găng (duy nhất):**

`1.1.1 → 2.1.1 → 3.1.1 → 3.1.2 → 3.2.1 → 3.3.1 → 3.3.2 → 3.3.3 → 4.2.2 → 4.3.1 → 4.3.2 → 5.2.2 → 5.3.1 → 5.3.2 → 6.1.1 → 6.2.2`

- Gồm **16 gói**, liên tục từ `1.1.1` (ES = 0) đến `6.2.2` (EF = 100); mọi quan hệ trên chuỗi là FS không Lag, tổng `D = 100` ngày bằng `T_dự án`.
- Chỉ có **một** đường găng. Các nhánh khác đều có `TF ≥ 1`; gần găng nhất là `5.2.1` (TF = 2). Nếu nhánh gần găng trễ vượt TF của nó sẽ sinh đường găng thứ hai song song.
- Trọng tâm tiến độ nằm ở chuỗi dữ liệu → đặc trưng → mô hình → API → giao diện → kiểm thử, phụ trách chính bởi `minhhihi01`, `glitchez1761` và `SonKhuat080706`.

## 9.3. PERT + CPM: xác suất hoàn thành đúng hạn (Z-score)

### Chuỗi găng và độ lệch chuẩn theo ngày

`σ_D,i = σ_i / (12 × số người) × 7` (quy đổi σ giờ của PERT sang ngày cùng quy ước với `D_i`).

| Mã WBS | D_i (ngày) | σ_i (giờ) | Số người | σ_D,i (ngày) | σ²_D,i |
|---|---:|---:|---:|---:|---:|
| 1.1.1 | 2 | 0.50 | 1 | 0.2917 | 0.0851 |
| 2.1.1 | 8 | 1.67 | 1 | 0.9742 | 0.9490 |
| 3.1.1 | 6 | 1.33 | 1 | 0.7758 | 0.6019 |
| 3.1.2 | 6 | 1.67 | 1 | 0.9742 | 0.9490 |
| 3.2.1 | 8 | 2.00 | 1 | 1.1667 | 1.3611 |
| 3.3.1 | 8 | 2.00 | 1 | 1.1667 | 1.3611 |
| 3.3.2 | 8 | 2.67 | 1 | 1.5575 | 2.4258 |
| 3.3.3 | 6 | 1.67 | 1 | 0.9742 | 0.9490 |
| 4.2.2 | 8 | 2.00 | 1 | 1.1667 | 1.3611 |
| 4.3.1 | 11 | 2.00 | 1 | 1.1667 | 1.3611 |
| 4.3.2 | 6 | 1.67 | 1 | 0.9742 | 0.9490 |
| 5.2.2 | 6 | 1.67 | 1 | 0.9742 | 0.9490 |
| 5.3.1 | 4 | 2.00 | 2 | 0.5833 | 0.3403 |
| 5.3.2 | 6 | 1.33 | 1 | 0.7758 | 0.6019 |
| 6.1.1 | 4 | 1.00 | 1 | 0.5833 | 0.3403 |
| 6.2.2 | 3 | 1.00 | 2 | 0.2917 | 0.0851 |
| **Tổng** | **100** | | | | **14.6698** |

- `D_CP = Σ D_i = 100` ngày (kết thúc ngày 10/03/2027).
- `Σ σ²_D,i = 14.67` ⇒ `σ_CP = √14.67 = 3.83` ngày.

### Z-score theo hạn chót

`Z = (T_mục tiêu − D_CP) / σ_CP`, tra phân phối chuẩn chuẩn hóa.

- **Hạn mới (CR-02):** `T = 156` ngày (05/05/2027): `Z = (156 − 100) / 3.83 = 14.62` ⇒ `P(X ≤ 156) > 99.99%`.
- Dự trữ dự án = `156 − 100 = 56` ngày ≈ `14.6 σ_CP`.

### Bảng nhạy cảm theo hạn chót

| Hạn T (ngày) | Ngày tương ứng | Z | P(X ≤ T) | Nhận xét |
|---:|---|---:|---:|---|
| 76 | 14/02/2027 (hạn gốc) | -6.27 | < 0.01% | Rất rủi ro: đường găng dài hơn hạn gốc 24 ngày; lý do phải có CR-02 |
| 100 | 10/03/2027 (đường găng) | 0.00 | 50.00% | Chỉ 50%, không nên cam kết khi chưa có đệm |
| 104 | 14/03/2027 | 1.04 | 85.18% | Xấp xỉ Z = +1 (≈ 84–85%) |
| 107 | 17/03/2027 | 1.83 | 96.62% | Vượt mức tin cậy 95% khuyến nghị |
| 156 | 05/05/2027 (hạn mới, CR-02) | 14.62 | > 99.99% | Đệm 56 ngày, an toàn |

Đối chiếu: để đạt `P = 84.13%` (`Z = +1`) cần `T = 100 + 1 × 3.83 ≈ 103.8` ngày; để đạt `95%` (`Z = +1.645`) cần `T = 100 + 1.645 × 3.83 ≈ 106.3` ngày.

### Nhận xét

1. Với hạn mới 156 ngày, `P(X ≤ T) > 99.99% ≥ 85%` nên **không bắt buộc phải nén tiến độ**. Tuy vậy, kết quả này **phụ thuộc vào việc CR-02 được duyệt**; với hạn gốc 76 ngày (14/02/2027) thì `Z ≈ -6.27` (xác suất ≈ 0%) và bắt buộc phải nén mạnh hoặc cắt phạm vi.
2. Các gói găng có độ bất định lớn nhất (σ_D lớn) là nơi cần canh chừng và là ứng viên nén ở Bước 3 nếu trễ: `3.3.2` (σ_D = 1.56 ngày), `3.2.1`/`3.3.1`, `4.2.2`/`4.3.1`, `5.3.1`.
3. Nén các gói có `TF > 0` không làm giảm tổng thời lượng dự án (vô ích). Khi nén một gói găng, đường găng có thể chuyển sang nhánh gần găng (xem bảng near-critical) nên sau mỗi lần nén phải chạy lại CPM.

### Giới hạn của kết quả

- Giả định độ bất định các gói độc lập; `σ` quy đổi tuyến tính theo quỹ giờ; phân phối tổng xấp xỉ chuẩn.
- Chưa Resource Leveling: các gói song song cùng một người (ví dụ `minhhihi01` với `3.2.1`, `3.2.2`, `3.3.1`) có thể cạnh tranh giờ công; nếu xếp tuần tự theo người thì lịch thực tế có thể dài hơn 100 ngày. Đệm 56 ngày là phần bảo vệ cho rủi ro này.
- Tuần Tết (01–07/02/2027) và hạn chót mới 156 ngày (05/05/2027) là **giả định/đề xuất** cần nhóm và giảng viên xác nhận.

## Trả lời câu hỏi tự đánh giá

**Câu 2 — Total Float khác Free Float thế nào? Có khi nào FF > TF không?** TF là thời gian một gói có thể trễ mà **không làm trễ hạn chót dự án**; FF là thời gian có thể trễ mà **không làm trễ ES của gói kế tiếp gần nhất**. FF chỉ xét ảnh hưởng tới gói liền sau nên luôn `FF ≤ TF`; không bao giờ có `FF > TF` (bảng trên kiểm chứng `FF ≤ TF` ở cả 38 gói).

**Câu 6 — Có thể có hai đường găng song song không?** Có, khi hai chuỗi đều có tổng thời lượng bằng nhau (cùng `TF = 0`). Khi đó rủi ro tiến độ tăng vì cả hai chuỗi đều phải được canh chừng; muốn rút ngắn dự án phải nén **cả hai**. Dự án này hiện chỉ có một đường găng, nhưng các nhánh gần găng có thể trở thành đường găng thứ hai nếu trễ.

**Câu 7 — Vì sao chỉ cộng phương sai của các gói găng?** Thời điểm hoàn thành dự án do chuỗi găng quyết định; các gói có `TF > 0` có dự trữ để hấp thụ biến động nên (trong xấp xỉ) không ảnh hưởng ngày kết thúc. Cộng phương sai của toàn bộ 38 gói sẽ phóng đại độ bất định của ngày kết thúc. Cộng phương sai (không cộng σ tuyến tính) vì các gói được giả định độc lập.
