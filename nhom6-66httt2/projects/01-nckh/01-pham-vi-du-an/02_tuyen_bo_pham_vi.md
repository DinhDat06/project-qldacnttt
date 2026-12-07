02. TUYÊN BỐ PHẠM VI DỰ ÁN
1. Thông tin tài liệu
Nội dung	Thông tin
Tên dự án	Ứng dụng trí tuệ nhân tạo xây dựng hệ thống tự động phát hiện URL và website lừa đảo (Phishing)
Nhóm thực hiện	nhom6-66httt2
Lớp học phần	QLDACNTT-66HTTT2
Giảng viên hướng dẫn	Cuong Do
Người phụ trách tài liệu	Khuất Duy Sơn – Thành viên (BA)
Phiên bản	1.0 – Bản dự thảo


2. Mục đích và tuyên bố phạm vi
Tài liệu này xác định những công việc và sản phẩm thuộc phạm vi của dự án, những nội dung không thuộc phạm vi, các tiêu chí dùng để nghiệm thu, cùng những giả định và ràng buộc trong quá trình thực hiện. Đây là căn cứ để nhóm thống nhất yêu cầu, phân chia công việc và hạn chế phát sinh các chức năng ngoài kế hoạch.

Dự án hướng tới xây dựng một hệ thống thử nghiệm ứng dụng trí tuệ nhân tạo để phân tích URL/website và hỗ trợ nhận diện dấu hiệu lừa đảo (Phishing). Người dùng có thể nhập một URL để hệ thống kiểm tra. Hệ thống sẽ xử lý dữ liệu đầu vào, trích xuất các đặc trưng phù hợp, đưa dữ liệu qua mô hình đã huấn luyện và trả về kết quả phân loại dự đoán, chẳng hạn Phishing hoặc Legitimate (hợp lệ).

Trong trường hợp có thể truy cập an toàn, hệ thống có thể thu thập thêm một số thông tin công khai của trang web để hỗ trợ việc phân tích. Nếu không thể truy cập website, hệ thống cần thông báo tình trạng và xử lý theo khả năng của phương pháp phân tích URL đã được nhóm xây dựng.

Phạm vi được giới hạn ở mức mô hình/hệ thống nguyên mẫu phục vụ học tập, nghiên cứu và trình diễn, không phải sản phẩm bảo mật thương mại hoặc công cụ bảo vệ tuyệt đối cho người dùng.
3. Sản phẩm bàn giao (Deliverables)
Mã	Sản phẩm bàn giao	Nội dung chính	Kết quả cần có
D01	Tài liệu phạm vi và yêu cầu	Mô tả mục tiêu, phạm vi, chức năng chính, giới hạn và tiêu chí nghiệm thu của hệ thống.	Các tài liệu Markdown được nhóm thống nhất và lưu trong thư mục dự án.
D02	Bộ dữ liệu phục vụ huấn luyện và kiểm thử	Tập hợp URL/website có nhãn Phishing hoặc Legitimate; ghi nhận nguồn dữ liệu, cách làm sạch, tiền xử lý và cách chia tập dữ liệu.	Bộ dữ liệu có cấu trúc, nhãn rõ ràng và có thể sử dụng lại cho quá trình thực nghiệm.
D03	Mô hình AI phát hiện Phishing	Xây dựng, huấn luyện và lựa chọn mô hình phù hợp; lưu mã nguồn và các thông số cần thiết để tái hiện quá trình huấn luyện/dự đoán.	Mô hình có thể nhận dữ liệu đã xử lý và trả về kết quả phân loại.
D04	Thành phần xử lý và dự đoán	Tiếp nhận URL, kiểm tra định dạng, trích xuất đặc trưng và gọi mô hình để lấy kết quả dự đoán. Có thể sử dụng FastAPI để cung cấp API.	Mã nguồn thành phần xử lý; API hoặc cách gọi mô hình được mô tả rõ ràng.
D05	Giao diện minh họa (nếu triển khai)	Giao diện đơn giản cho phép người dùng nhập URL, gửi yêu cầu kiểm tra và xem kết quả.	Bản giao diện chạy thử được; có thể sử dụng Node.js nếu nhóm triển khai giao diện web.
D06	Báo cáo kiểm thử và đánh giá mô hình	Mô tả kịch bản kiểm thử, kết quả thực nghiệm và các chỉ số đánh giá như Accuracy, Precision, Recall, F1-score; nêu các hạn chế còn tồn tại.	Báo cáo có số liệu và nhận xét dựa trên tập kiểm thử, không chỉ nêu kết luận chung.
D07	Hướng dẫn cài đặt và sử dụng	Hướng dẫn chuẩn bị môi trường, cài đặt thư viện, chạy chương trình/API và thực hiện một lượt kiểm tra URL.	Tài liệu hướng dẫn đủ để thành viên khác trong nhóm chạy thử theo các bước đã mô tả.


Lưu ý: D05 phụ thuộc vào quyết định triển khai giao diện của nhóm. Nếu không xây dựng giao diện riêng, nhóm cần có cách chạy thử thay thế (ví dụ gọi API hoặc chạy chương trình từ dòng lệnh) và hướng dẫn rõ trong D07.
4. Tiêu chí nghiệm thu (Acceptance Criteria)
Sản phẩm được xem là đáp ứng phạm vi khi thỏa mãn các tiêu chí sau:
Mã	Hạng mục nghiệm thu	Tiêu chí cần đạt	Cách kiểm tra
AC01	Tài liệu dự án	Có đủ tài liệu về phạm vi, sản phẩm bàn giao, tiêu chí nghiệm thu, In-Scope, Out-of-Scope, giả định và ràng buộc. Nội dung thống nhất với đề tài và phân công của nhóm.	Đối chiếu các tệp tài liệu trong thư mục dự án.
AC02	Bộ dữ liệu	Dữ liệu có nhãn phân loại rõ ràng; nguồn dữ liệu và các bước tiền xử lý được ghi lại. Tập huấn luyện và tập kiểm thử được tách riêng để đánh giá mô hình.	Kiểm tra cấu trúc dữ liệu, nhãn, mô tả nguồn và mã tiền xử lý/chia tập.
AC03	Mô hình AI	Mô hình có thể được huấn luyện hoặc nạp lại và thực hiện dự đoán trên dữ liệu đầu vào theo định dạng đã quy định.	Chạy thử quá trình nạp mô hình và dự đoán trên các mẫu kiểm tra.
AC04	Chức năng kiểm tra URL	Người dùng hoặc chương trình có thể gửi một URL hợp lệ; hệ thống tiếp nhận và thực hiện quy trình phân tích.	Thử với nhiều URL hợp lệ thuộc các nhóm dữ liệu khác nhau.
AC05	Kiểm tra dữ liệu đầu vào	URL sai định dạng hoặc đầu vào rỗng được thông báo phù hợp; không làm chương trình dừng đột ngột.	Thử với đầu vào rỗng, thiếu giao thức, sai định dạng và ký tự không hợp lệ.
AC06	Kết quả dự đoán	Hệ thống trả về nhãn dự đoán Phishing hoặc Legitimate. Nếu mô hình hỗ trợ, có thể hiển thị thêm điểm dự đoán/mức độ tin cậy; kết quả cần được ghi rõ là dự đoán của mô hình.	Kiểm tra đầu ra với các mẫu có nhãn đã biết và đối chiếu định dạng kết quả.
AC07	Đánh giá mô hình	Báo cáo có ít nhất các chỉ số Accuracy, Precision, Recall, F1-score và ma trận nhầm lẫn (Confusion Matrix), kèm nhận xét về kết quả.	Đối chiếu báo cáo với kết quả chạy trên tập kiểm thử độc lập.
AC08	Kiểm thử hệ thống	Các chức năng chính được kiểm tra; lỗi phát hiện trong quá trình thử nghiệm được ghi nhận. Hệ thống xử lý được trường hợp website không truy cập được mà không bị treo hoặc dừng bất thường.	Thực hiện và lưu kết quả các kịch bản kiểm thử chức năng và lỗi đầu vào/kết nối.
AC09	Hướng dẫn và trình diễn	Có hướng dẫn chạy thử; nhóm có thể trình diễn được quy trình từ nhập URL đến nhận kết quả dự đoán trong môi trường đã chuẩn bị.	Một thành viên khác làm theo tài liệu và chạy thử thành công.


4.1. Ngưỡng kỹ thuật đề xuất để nhóm thống nhất
Tài liệu phân công ban đầu chưa nêu ngưỡng độ chính xác, thời gian phản hồi hoặc số lượng mẫu kiểm thử cụ thể. Vì vậy, nhóm cần thống nhất các ngưỡng này với nhau và với giảng viên hướng dẫn trước khi coi chúng là điều kiện nghiệm thu chính thức.

Nhóm có thể cân nhắc các mục tiêu ban đầu sau:
- Chất lượng mô hình: đặt mục tiêu F1-score từ 0,80 trở lên trên tập kiểm thử độc lập. Nếu dữ liệu thực tế không cho phép đạt ngưỡng này, cần báo cáo trung thực kết quả và phân tích nguyên nhân thay vì điều chỉnh số liệu.
- Thời gian phản hồi: đặt mục tiêu xử lý một URL trong tối đa 5 giây trong môi trường thử nghiệm ổn định, không tính thời gian chờ bất thường do website bên ngoài hoặc đường truyền mạng.
- Kiểm thử: chuẩn bị các mẫu URL thuộc cả hai lớp Phishing và Legitimate, bao gồm trường hợp URL không hợp lệ hoặc website không truy cập được.
Các con số trên là đề xuất lập kế hoạch, không phải yêu cầu đã được xác nhận trong tài liệu phân công ban đầu.
5. Phạm vi thực hiện (In-Scope)
Các công việc sau đây thuộc phạm vi dự án:
1. Khảo sát và xác định yêu cầu: tìm hiểu bài toán phát hiện URL/website lừa đảo; xác định đầu vào, đầu ra và quy trình hoạt động cơ bản của hệ thống.
2. Thu thập và chuẩn bị dữ liệu: tìm kiếm, lựa chọn bộ dữ liệu URL/website có nhãn; kiểm tra dữ liệu, xử lý dữ liệu thiếu/trùng lặp và chuẩn hóa dữ liệu phù hợp với mô hình.
3. Phân tích đặc trưng: nghiên cứu và lựa chọn các đặc trưng có thể dùng để nhận diện URL/website đáng ngờ, trong phạm vi dữ liệu và thời gian của dự án.
4. Xây dựng mô hình AI: lựa chọn thuật toán phù hợp, huấn luyện mô hình, thử nghiệm và so sánh kết quả bằng các chỉ số đánh giá.
5. Xây dựng chức năng kiểm tra: tiếp nhận URL, xác thực đầu vào, thực hiện tiền xử lý/trích xuất đặc trưng và trả kết quả dự đoán từ mô hình.
6. Tích hợp và trình diễn: tích hợp các thành phần thành một nguyên mẫu có thể chạy thử; xây dựng giao diện đơn giản nếu điều kiện của nhóm cho phép.
7. Kiểm thử và đánh giá: kiểm tra chức năng chính, kiểm tra trường hợp lỗi, đánh giá mô hình trên tập kiểm thử và ghi nhận hạn chế.
8. Hoàn thiện tài liệu: chuẩn bị báo cáo, hướng dẫn cài đặt/sử dụng và mã nguồn cần thiết để bàn giao, trình diễn.
6. Ngoài phạm vi thực hiện (Out-of-Scope)
Các nội dung sau không thuộc phạm vi cam kết của dự án hiện tại:
1. Phát triển tiện ích mở rộng (extension) cho trình duyệt hoặc ứng dụng cài đặt trên điện thoại.
2. Tích hợp hệ thống vào email, ngân hàng, mạng xã hội, cổng thanh toán hoặc hệ thống bảo mật doanh nghiệp.
3. Giám sát Internet liên tục theo thời gian thực, tự động phát hiện mọi website mới xuất hiện hoặc vận hành một hệ thống cảnh báo quy mô lớn.
4. Tự động chặn, gỡ bỏ website, gửi khiếu nại đến nhà cung cấp dịch vụ hoặc can thiệp vào hệ thống của bên thứ ba.
5. Cam kết phát hiện chính xác 100% mọi website lừa đảo, bao gồm các phương thức lừa đảo mới mà dữ liệu huấn luyện chưa từng ghi nhận.
6. Phân tích sâu các website yêu cầu đăng nhập, vượt cơ chế xác thực, CAPTCHA, tường lửa hoặc các biện pháp kiểm soát truy cập.
7. Thu thập thông tin đăng nhập, mật khẩu, mã OTP, dữ liệu thanh toán hoặc dữ liệu cá nhân của người truy cập.
8. Xây dựng hoặc phát tán website lừa đảo, thực hiện tấn công mạng hay kiểm thử xâm nhập trái phép. Dự án chỉ tập trung vào mục đích nhận diện và phòng tránh Phishing.
9. Triển khai thương mại, cung cấp dịch vụ có cam kết SLA, hỗ trợ vận hành 24/7 hoặc bảo trì lâu dài sau khi kết thúc học phần.
10. Mua hoặc sử dụng dịch vụ/API trả phí, hạ tầng máy chủ chuyên dụng hoặc nguồn dữ liệu có bản quyền khi chưa được nhóm và giảng viên thống nhất.
7. Giả định (Assumptions)
1. Nhóm có thể tìm được bộ dữ liệu URL/website phục vụ nghiên cứu, có nhãn Phishing và Legitimate, đồng thời được phép sử dụng cho mục đích học tập.
2. Nhãn dữ liệu được cung cấp hoặc gán có độ tin cậy nhất định; nhóm sẽ kiểm tra và ghi nhận các vấn đề về dữ liệu nếu phát hiện.
3. Thành viên có máy tính và môi trường phát triển đáp ứng yêu cầu tối thiểu để xử lý dữ liệu, huấn luyện mô hình và chạy thử hệ thống.
4. Có kết nối Internet khi cần tải dữ liệu hoặc kiểm tra một số thông tin công khai của website. Việc truy cập website bên ngoài có thể thất bại và không được xem là lỗi hoàn toàn của mô hình.
5. Dự án được thực hiện trong khuôn khổ học phần, với thời gian, nhân lực và tài nguyên có giới hạn; do đó sản phẩm ưu tiên tính khả thi, khả năng giải thích và trình diễn.
6. Người dùng thử nghiệm cung cấp URL để kiểm tra và hiểu rằng kết quả do mô hình dự đoán chỉ mang tính tham khảo.
7. Khi không thể lấy nội dung website, nhóm có thể giới hạn phân tích ở URL và các đặc trưng đã trích xuất được; giới hạn này cần được thể hiện trong kết quả hoặc tài liệu hướng dẫn.
8. Ràng buộc (Constraints)
8.1. Ràng buộc về công nghệ và môi trường
- Công cụ quản lý và soạn thảo tài liệu: Markdown, GitHub/VS Code, Excel và Draw.io/Mermaid.
- Hệ điều hành dự kiến: Windows 10/11 hoặc Ubuntu 22.04.
- Môi trường Python: phiên bản từ 3.10 trở lên.
- Thư viện/mô hình AI dự kiến: Scikit-learn hoặc PyTorch, tùy phương án kỹ thuật nhóm lựa chọn.
- Backend dự kiến: FastAPI nếu cần xây dựng API.
- Giao diện web: Node.js từ 18.x trở lên nếu nhóm quyết định triển khai giao diện.
- Các công nghệ cuối cùng phải phù hợp với năng lực thành viên, tài nguyên máy tính và thời gian thực hiện.
8.2. Ràng buộc về dữ liệu
- Chất lượng mô hình phụ thuộc vào độ đầy đủ, độ chính xác và tính đại diện của bộ dữ liệu.
- Dữ liệu có thể mất cân bằng giữa hai lớp Phishing và Legitimate; nhóm cần kiểm tra và nêu rõ ảnh hưởng khi đánh giá.
- URL và website có thể thay đổi theo thời gian; một URL từng hợp lệ có thể bị thay đổi hoặc ngược lại.
- Nhóm phải tuân thủ điều khoản sử dụng của nguồn dữ liệu và chỉ thu thập thông tin cần thiết cho bài toán.
8.3. Ràng buộc về thời gian và nguồn lực
- Công việc phải hoàn thành trong thời gian của học phần và theo kế hoạch chung của nhóm.
- Nhóm có 4 thành viên với các vai trò PM, BA, Dev/AI và QA/PMO như trong tài liệu phân công.
- Không mặc định có ngân sách cho API, dữ liệu, máy chủ hoặc phần mềm thương mại; ưu tiên công cụ và tài nguyên miễn phí/phù hợp với điều kiện học tập.
8.4. Ràng buộc về an toàn và quyền riêng tư
- Chỉ phân tích dữ liệu công khai và URL do người dùng cung cấp; không yêu cầu người dùng nhập thông tin đăng nhập hoặc dữ liệu nhạy cảm.
- Không tự động gửi biểu mẫu, đăng nhập, tải tệp hoặc thực hiện hành động có thể gây tác động đến website được kiểm tra.
- Việc truy cập website bên ngoài phải có giới hạn và tuân thủ quy định, điều khoản sử dụng có liên quan.
- Kết quả phân loại chỉ là hỗ trợ nhận diện rủi ro, không thay thế kết luận của chuyên gia hoặc các biện pháp bảo mật khác.
9. Điều kiện xem xét thay đổi phạm vi
Mọi yêu cầu bổ sung hoặc thay đổi làm phát sinh chức năng, sản phẩm bàn giao, công nghệ, thời gian hoặc nguồn lực ngoài nội dung đã nêu cần được nhóm xem xét trước khi thực hiện. Nhóm ghi nhận lý do thay đổi, tác động dự kiến đến tiến độ và sản phẩm, sau đó thống nhất với nhóm trưởng và các thành viên liên quan. Những thay đổi ảnh hưởng đáng kể đến mục tiêu hoặc cam kết của dự án cần được trao đổi với giảng viên hướng dẫn.

Quy trình chi tiết và trách nhiệm phê duyệt thay đổi phạm vi được trình bày trong tài liệu 04_raci_va_kiem_soat_pham_vi.md.
10. Xác nhận phạm vi
Vai trò	Người xác nhận	Trạng thái
Nhóm trưởng (PM)	Nguyễn Đình Đạt	Chờ xác nhận
Phụ trách phạm vi (BA)	Khuất Duy Sơn	Chờ xác nhận
Phụ trách kỹ thuật/AI (Dev/AI)	Chu Văn Minh	Chờ xác nhận
Phụ trách kiểm thử/PMO (QA/PMO)	Đỗ Mạnh Hùng	Chờ xác nhận
Giảng viên hướng dẫn	Cuong Do	Chờ xác nhận (nếu cần)


Ghi chú về tên tệp: Tài liệu phân công của nhóm ghi tên tệp chính thức là 02_tuyen_bo_pham_vi.md. Tệp này được xuất theo tên bạn yêu cầu là 02_phu_trach_pham_vi.md; khi đưa vào thư mục nộp bài, bạn nên đổi tên thành 02_tuyen_bo_pham_vi.md để khớp cấu trúc dự án.
