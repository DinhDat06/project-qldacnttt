# 01. Khảo sát bài toán Phishing và hạn chế của các phương pháp hiện có (WBS 2.1.1, Issue #11)

> **Người phụ trách:** `SonKhuat080706` (BA). **Trạng thái:** bản nháp ngày 21/12/2026, chờ nhóm rà soát.
> **Nguồn dùng để viết:** hai bài NCKH gốc của nhóm trong `01-pham-vi-du-an/tai_lieu_nckh_goc/` (bài [2] đọc gần như toàn bộ; bài [1] đọc các mục 2, 3, 4.5 và 6) và trang mô tả bộ dữ liệu PhiUSIIL trên UCI. Mọi con số và nhận định kỹ thuật bên dưới đều gắn với nguồn ở mục 7; chỗ nào là nhận định của nhóm sẽ ghi rõ là "nhận định của nhóm".

## 1. Bài toán Phishing và bài toán Phishing/Legitimate

**Phishing** là kiểu tấn công lừa người dùng tiết lộ thông tin nhạy cảm như tên đăng nhập, mật khẩu, thông tin thẻ hoặc danh tính. Kẻ tấn công dựng một trang web giả mạo giống trang của một thương hiệu quen thuộc, gửi đường dẫn cho nhiều nạn nhân qua email hoặc mạng xã hội, rồi dùng kỹ thuật lừa đảo xã hội để nạn nhân nhập thông tin vào trang giả [2]. Phishing là một trường hợp của "URL độc hại" (malicious URL), nhóm URL phát tán thư rác, phishing, tải mã độc tự động, v.v., gây thiệt hại hàng tỉ đô la mỗi năm [1].

**Bài toán phân loại Phishing/Legitimate** trong dự án được phát biểu như một bài toán học máy có giám sát nhị phân:

- **Đầu vào:** một URL (và tùy chọn nội dung trang tương ứng).
- **Đầu ra:** nhãn `phishing` hoặc `legitimate` kèm xác suất `p`. URL bị coi là phishing nếu `p` lớn hơn hoặc bằng một ngưỡng cấu hình, ngược lại là hợp pháp [2].
- **Huấn luyện:** mô hình học từ tập URL đã gán nhãn. Tập URL hợp pháp thường lấy từ các danh sách trang hàng đầu (Alexa, Tranco), tập phishing từ PhishTank hoặc OpenPhish [2]. Cách xây dựng tập dữ liệu này cũng là cách nhóm đã chọn ở các tài liệu phạm vi (xem `03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md`, mục 5.3).

**Chỉ số đánh giá.** Hai chỉ số quan trọng nhất là Recall (tỉ lệ phát hiện đúng URL phishing) và FPR (tỉ lệ URL hợp pháp bị báo nhầm là phishing). Chúng đánh đổi nhau: đặt ngưỡng bằng 0 sẽ có Recall 100% nhưng FPR cao nhất. Bài [2] lập luận rằng FPR 10^-1 (trung bình 1 trong 10 trang hợp pháp bị cảnh báo) là không chấp nhận được cho việc duyệt web, và trong triển khai thực tế người ta xem xét Recall tại FPR 10^-3 hoặc thấp hơn. Vì vậy, ngoài Accuracy và F1, báo cáo của nhóm cần có **Recall tại FPR thấp** để đánh giá đúng ý nghĩa thực tế.

## 2. Các hướng phát hiện hiện có

Theo nguyên lý, có hai nhóm lớn [1]: (a) blacklist/heuristic, (b) học máy. Học máy lại được chia theo loại dữ liệu đầu vào [2], như bảng dưới.

| Hướng | Dữ liệu đầu vào | Cách làm tóm tắt | Nguồn |
|---|---|---|---|
| Blacklist | URL | Tra URL trong danh sách URL độc hại đã biết; nếu có thì cảnh báo | [1], [2] |
| Heuristic / signature | Nội dung trang, hành vi thực thi | Tạo "chữ ký" cho các kiểu tấn công phổ biến; có nhánh phân tích hành vi thực thi cần truy cập trang trong môi trường cô lập | [1] |
| ML trên URL | Chuỗi URL | Rút đặc trưng từ chuỗi URL (độ dài, số ký tự đặc biệt, độ dài từng thành phần, v.v.) rồi huấn luyện bộ phân loại | [1], [2] |
| DL trên URL | Chuỗi URL | Mã hóa từng ký tự thành vectơ rồi dùng CNN, LSTM hoặc CNN+LSTM, không cần tự thiết kế đặc trưng | [2] |
| ML/DL trên nội dung trang | HTML, URL | Đặc trưng từ HTML như form, thẻ `<input>`, từ khóa nhạy cảm, tỉ lệ liên kết ngoài; huấn luyện, ví dụ Random Forest | [1], [2] |
| DL trên ảnh chụp trang | Ảnh chụp màn hình, logo | So sánh hình ảnh/logo với danh sách thương hiệu hay bị giả mạo (ví dụ mạng Siamese, Phishpedia) | [2] |

Về các đặc trưng, Sahoo và cộng sự [1] phân loại thành đặc trưng blacklist, đặc trưng từ vựng (lexical) tính từ chuỗi URL, đặc trưng theo máy chủ (host-based), đặc trưng theo nội dung (HTML, JavaScript, hình ảnh) và các đặc trưng khác (ngữ cảnh, độ phổ biến). Về thuật toán, nhóm đó điểm qua học theo lô (SVM, hồi quy logistic, cây quyết định), học trực tuyến, học biểu diễn bằng học sâu và một số phương pháp khác [1].

## 3. Hạn chế của các phương pháp hiện có

### 3.1. Blacklist và heuristic

- **Không phát hiện được URL mới.** Danh sách không thể bao quát mọi URL độc hại, vì URL mới có thể được tạo ra hằng ngày, đặc biệt khi kẻ tấn công sinh URL bằng thuật toán [1]. Blacklist chỉ biết những trang đã được trình thu thập phân tích trước [2].
- **Bị qua mặt bởi kỹ thuật né tránh.** Trình thu thập dễ bị ảnh hưởng bởi kỹ thuật cloaking (trang hiển thị nội dung vô hại khi bị crawler truy cập), và blacklist khó xử lý khi kẻ tấn công dùng liên kết chuyển hướng [2].
- **Heuristic chỉ phủ được các kiểu tấn công đã biết,** và có thể bị vượt qua bằng kỹ thuật làm rối (obfuscation). Nhánh phân tích hành vi cần truy cập trang thật, nên tốn tài nguyên và nguy hiểm nếu không chạy trong môi trường cô lập [1].
- **Ưu điểm cần ghi nhận:** blacklist nhanh, mở rộng tốt, tra cứu được ngay trên máy người dùng và bảo vệ quyền riêng tư, nên vẫn được dùng rộng rãi [1], [2].

### 3.2. Học máy trên URL

- **Thông tin hạn chế.** Mô hình chỉ biết những gì có trong chuỗi URL. Kẻ tấn công tự chọn tên miền và hoàn toàn kiểm soát phần đường dẫn phía sau, nên dễ né mô hình chỉ dựa vào URL; URL rút gọn cung cấp càng ít thông tin hơn [2].
- **Phải tự thiết kế đặc trưng.** Danh sách đặc trưng khó đầy đủ và phải cập nhật liên tục vì hệ sinh thái tấn công thay đổi [2]. Một số đặc trưng bên ngoài (WHOIS, uy tín IP/tên miền) làm tăng độ trễ mạng hoặc cần cơ sở dữ liệu luôn cập nhật [2]; đặc trưng theo máy chủ có thể tốn thời gian thu thập, thiếu hoặc nhiễu vì địa chỉ IP/DNS thay đổi và nhiều URL độc hại chỉ sống rất ngắn [1].
- **Số dương tính giả ngoài thực tế.** Bài [2] dẫn một nghiên cứu phát hiện phishing trên Internet trong đó mô hình học sâu dựa trên URL (URLNet) sinh nhiều dương tính giả.

### 3.3. Học máy trên nội dung trang

- Nội dung trang cung cấp nhiều thông tin hơn nên thường chính xác hơn mô hình chỉ dùng URL, trong đó đặc trưng HTML đóng góp đáng kể [2].
- **Chi phí trích xuất cao.** Phải tải trang rồi mới rút đặc trưng, nên có độ trễ mạng; riêng việc này trong lúc suy luận ảnh hưởng thời gian chờ của người dùng [2]. Với Sahoo và cộng sự, đặc trưng nội dung là loại "nặng" và còn phát sinh lo ngại về an toàn khi tải trang [1].
- **Vẫn bị né tránh.** Kẻ tấn công có thể thao túng các đặc trưng quan trọng hoặc dùng JavaScript tạo nội dung động để che giấu trang [2].

### 3.4. Học sâu trên ảnh chụp trang

- Cách tiếp cận so sánh logo/giao diện với danh sách thương hiệu bảo vệ (khoảng vài trăm trang; danh sách 100 trang bị giả mạo nhiều nhất bao phủ khoảng 95% các cuộc tấn công theo [2]) không cần tập dữ liệu phishing lớn, và đạt hiệu quả cao.
- **Nhược điểm:** phải tải đầy đủ trang rồi chụp ảnh, mất khoảng 2 giây, quá chậm cho suy luận thời gian thực trong trình duyệt; mô hình nhận diện đối tượng dễ bị tấn công đối kháng (adversarial) [2].

### 3.5. Hạn chế chung của học máy

Cả hai bài đều chỉ ra các vấn đề chung. Bảng dưới tổng hợp, kèm ý nghĩa với dự án.

| Vấn đề | Nội dung theo nguồn | Ảnh hưởng tới dự án (nhận định của nhóm) |
|---|---|---|
| Khó có nhãn | Dữ liệu có nhãn ít so với toàn bộ web; một trong những tập công khai lớn nhất trong giới học thuật khi đó chỉ khoảng 2,4 triệu URL [1] | Phải dùng dữ liệu công khai (PhiUSIIL), ghi nguồn và giấy phép |
| Dữ liệu và đặc trưng khó thu thập | URL có thể đã ngừng hoạt động, IP/DNS thay đổi [1] | Ưu tiên đặc trưng tính được từ chính chuỗi URL khi chạy API |
| Concept drift (phân phối thay đổi theo thời gian) | Phân phối URL độc hại thay đổi do kẻ tấn công thay đổi hành vi; mô hình cần huấn luyện lại thường xuyên, thực tế công nghiệp huấn luyện lại ít nhất mỗi tuần [1], [2] | Mô hình của nhóm là bản prototype huấn luyện một lần; cần ghi hạn chế này trong báo cáo |
| Đánh giá trên tập offline | Mô hình thường được huấn luyện và kiểm thử trên các phần của cùng một tập, nên sai lệch và liên kết hết hạn ít ảnh hưởng; cần nghiên cứu dài hạn ngoài thực tế [2] | Kết quả trên tập kiểm thử không đảm bảo kết quả ngoài thực tế |
| Kẻ tấn công né tránh | Cloaking, tấn công đối kháng; URL rút gọn, chuyển hướng [1], [2] | Nêu rõ trong phần giới hạn (Out-of-Scope) |
| Giải thích mô hình | Khó biết vì sao một URL bị coi là độc hại, nhất là với học sâu [1] | Giao diện (D5) nên hiển thị các dấu hiệu cảnh báo chính |
| Đa tầng bảo vệ | Không phương pháp nào hoàn hảo; thực tế kết hợp nhiều mô hình với quy tắc, danh sách hợp pháp và nguồn tình báo mối đe dọa [2] | Hệ thống của nhóm chỉ là một lớp trong nhiều lớp |

## 4. Kết luận cho phạm vi dự án

1. **Chọn học máy trên URL cho baseline.** Đây là hướng nhanh nhất, không cần tải trang nên không có độ trễ mạng và phù hợp để gắn vào API thời gian thực [2]. Hạn chế chính cần ghi nhận: thông tin hạn chế và dễ bị né tránh (mục 3.2).
2. **Dùng đặc trưng HTML như tùy chọn.** Đặc trưng nội dung chính xác hơn nhưng tốn thời gian và có rủi ro an toàn [1], [2]; nên có phương án quay về đặc trưng chỉ dựa trên URL (khớp 3.2.2 trong WBS và mục 5.4 của file 01 TH3).
3. **Đánh giá bằng nhiều chỉ số.** Ngoài Accuracy, Precision, Recall, F1 và thời gian phản hồi (theo D6), nên báo cáo Recall tại FPR thấp [2].
4. **Ghi rõ giới hạn** về né tránh, concept drift và đánh giá offline trong báo cáo cuối (D6), như bảng ở mục 3.5.

## 5. Bộ dữ liệu PhiUSIIL trong bối cảnh khảo sát

PhiUSIIL Phishing URL Dataset gồm 235.795 URL (134.850 hợp pháp và 100.945 phishing), rút đặc trưng từ chuỗi URL và mã nguồn trang web, và dùng URL mới nhất tại thời điểm xây dựng [3]. Nhóm đã tải và kiểm tra bộ dữ liệu ngày 21/12/2026 (xem mục 7.5 của file 01 TH3: số dòng, nhãn, số URL trùng, mã băm).

**Lưu ý của nhóm:** vì dữ liệu gồm cả đặc trưng rút từ trang web, không phải cột nào cũng tính được khi API chỉ nhận một URL. Việc kiểm từng cột được giao ở WBS 3.2.1 (xem mục 5.4 của file 01 TH3).

## 6. Hạn chế của bản khảo sát này

- Chỉ dựa trên hai bài tổng quan gốc của nhóm (bài [1] mới đọc các mục liên quan, chưa đọc kỹ mục 4 về từng thuật toán) và trang mô tả PhiUSIIL; chưa đọc từng bài nghiên cứu mà hai bài tổng quan dẫn lại (URLNet, CANTINA+, Phishpedia, VisualPhishNet, v.v.), nên chỉ trích lại nhận định của hai bài tổng quan, không tự kiểm chứng.
- Nhận định ghi "nhận định của nhóm" là suy luận cho dự án, không phải kết luận của các bài báo.
- Bài [1] là bản tổng quan năm 2019 nên có thể thiếu các công trình mới; bài [2] công bố năm 2022.

## 7. Tài liệu tham khảo

1. D. Sahoo, C. Liu, S. C. H. Hoi, "Malicious URL Detection using Machine Learning: A Survey," arXiv:1701.07179v3 [cs.LG], 21/08/2019. Tệp gốc: `01-pham-vi-du-an/tai_lieu_nckh_goc/1701.07179v3.pdf`.
2. D. M. Divakaran, A. Oest, "Phishing Detection Leveraging Machine Learning and Deep Learning: A Review," IEEE Security & Privacy, 2022; arXiv:2205.07411v1 [cs.CR]. Tệp gốc: `01-pham-vi-du-an/tai_lieu_nckh_goc/2205.07411v1.pdf`.
3. A. Prasad, S. Chandra, "PhiUSIIL: A diverse security profile empowered phishing URL detection framework based on similarity index and incremental learning," Computers & Security, 2023, 103545. DOI: [10.1016/j.cose.2023.103545](https://doi.org/10.1016/j.cose.2023.103545). Bộ dữ liệu: [UCI Machine Learning Repository, dataset 967](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset), giấy phép CC BY 4.0, truy cập 21/12/2026. (Nội dung bài báo [3] chưa được nhóm đọc toàn văn; chỉ dùng mô tả của trang UCI.)

## 8. Đối chiếu tiêu chí nghiệm thu của Issue #11

| Tiêu chí | Đáp ứng ở | Trạng thái |
|---|---|---|
| Giải thích bài toán Phishing/Legitimate và hạn chế của các phương pháp hiện có | Mục 1, 2, 3 | Đã có bản nháp |
| Có trích dẫn nguồn học thuật, gồm tài liệu NCKH gốc phù hợp | Mục 7 ([1], [2] là tài liệu NCKH gốc) | Đã có; chờ nhóm rà soát |
