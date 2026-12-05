# Hướng Dẫn Nộp Tài Liệu, Mã Nguồn Và Báo Cáo Đồ Án (Quản Lý Dự Án Công Nghệ Thông Tin)

Kho lưu trữ này được thiết lập để quản lý và thu thập tài liệu quản lý dự án, mã nguồn (nếu có) và báo cáo đồ án của các nhóm sinh viên học phần Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT). Sinh viên thực hiện tham gia, cộng tác và nộp bài thông qua hệ thống Git và GitHub theo đúng các quy chuẩn kỹ thuật được mô tả dưới đây.

---

## 1. Quy Chuẩn Đặt Tên Thư Mục Nhóm

Mỗi nhóm sinh viên bắt buộc phải tạo duy nhất một thư mục riêng biệt tại cấp cao nhất (root) của kho lưu trữ.

### 1.1. Cấu trúc định danh thư mục
- **Cú pháp quy định:** `<ten-nhom>-<ten-lop>`
- **Ví dụ chuẩn:**
  - Nhóm 01 lớp 65CNTT1: `nhom01-65cntt1`
  - Nhóm 02 lớp 65HTTT: `nhom02-65httt`
  - Nhóm 05 lớp CNTT1: `nhom05-cntt1`

### 1.2. Ràng buộc kỹ thuật về tên thư mục
- Toàn bộ ký tự viết thường (lowercase).
- Không sử dụng ký tự tiếng Việt có dấu.
- Không sử dụng dấu khoảng trắng (space).
- Các thành phần được phân tách duy nhất bằng dấu gạch ngang (`-`).
- Không sử dụng các ký tự đặc biệt khác (`@`, `#`, `$`, `%`, `&`, `_`, `/`, `\`).

---

## 2. Quy Chuẩn Tạo Và Quản Lý Nhánh Riêng Biệt Cho Từng Nhóm (Branching Strategy)

Để đảm bảo tính độc lập và tránh xung đột tệp tin giữa các nhóm, quy định về phân nhánh (branching) được áp dụng bắt buộc như sau:

### 2.1. Quy tắc phân nhánh cốt lõi
- **Tuyệt đối cấm commit hoặc push trực tiếp vào nhánh `main`:** Nhánh `main` là nhánh tích hợp cuối cùng của học phần, chỉ được cập nhật thông qua Pull Request sau khi giảng viên kiểm duyệt và nghiệm thu.
- **Mỗi nhóm bắt buộc phải có một nhánh làm việc riêng:** Toàn bộ quá trình xây dựng tài liệu dự án, phát triển mã nguồn và cập nhật tiến độ của nhóm phải được thực hiện trên nhánh riêng của nhóm đó.

### 2.2. Cú pháp định danh nhánh nhóm
- **Cú pháp chuẩn:** `<ten-nhom>-<ten-lop>` (trùng khớp 1-1 với tên thư mục của nhóm để đồng bộ quản lý).
- **Ví dụ chuẩn:**
  - Nhóm 01 lớp 65CNTT1: `nhom01-65cntt1`
  - Nhóm 02 lớp 65HTTT: `nhom02-65httt`
  - Nhóm 05 lớp CNTT1: `nhom05-cntt1`

### 2.3. Quy trình Fork và tạo nhánh nhóm
Sinh viên không có quyền ghi (Write) trực tiếp vào kho lưu trữ gốc. Mỗi nhóm thực hiện theo mô hình Fork và Pull Request:
1. Nhóm trưởng thực hiện **Fork** kho lưu trữ gốc `https://github.com/oanhcuongdo/project-qldacnttt` về tài khoản GitHub cá nhân (nút **Fork** trên giao diện GitHub).
2. Nhóm trưởng thêm các thành viên làm Collaborator của kho Fork (**Settings** -> **Collaborators**) để cùng đẩy tài liệu và mã nguồn lên nhánh nhóm.
3. Nhóm trưởng clone kho Fork, khai báo kho gốc là `upstream` và tạo nhánh riêng của nhóm:
```bash
# 1. Clone kho Fork của nhóm trưởng
git clone https://github.com/<github-nhom-truong>/project-qldacnttt.git
cd project-qldacnttt

# 2. Khai báo kho gốc là upstream
git remote add upstream https://github.com/oanhcuongdo/project-qldacnttt.git

# 3. Tạo và chuyển sang nhánh riêng của nhóm từ main mới nhất
git checkout main
git pull upstream main
git checkout -b <ten-nhom>-<ten-lop>

# 4. Đẩy nhánh riêng của nhóm lên kho Fork
git push -u origin <ten-nhom>-<ten-lop>
```
*Ví dụ cụ thể:*
```bash
git checkout -b nhom01-65cntt1
git push -u origin nhom01-65cntt1
```
*Lưu ý:* Trong mô hình này, `origin` là kho Fork của nhóm, `upstream` là kho gốc của giảng viên. Lệnh `git push` tới `upstream` bị từ chối (HTTP 403) và không được sử dụng.

### 2.4. Quy trình đồng bộ giữa các thành viên trong cùng một nhóm
Các thành viên trong cùng một nhóm cộng tác trên nhánh của nhóm mình theo các bước:
1. Lấy danh sách nhánh mới nhất từ GitHub:
   ```bash
   git fetch origin
   ```
2. Chuyển sang làm việc trên nhánh của nhóm:
   ```bash
   git checkout --track origin/<ten-nhom>-<ten-lop>
   ```
   *(Trường hợp đã có nhánh cục bộ, chỉ cần chạy: `git checkout <ten-nhom>-<ten-lop>`)*
3. Trước khi bắt đầu chỉnh sửa hoặc thêm tệp, luôn kéo dữ liệu mới nhất của nhóm về:
   ```bash
   git pull origin <ten-nhom>-<ten-lop>
   ```
4. Đẩy kết quả công việc sau khi commit lên nhánh nhóm:
   ```bash
   git push origin <ten-nhom>-<ten-lop>
   ```

---

## 3. Quy Chuẩn Cấu Trúc Thư Mục Của Nhóm

Toàn bộ hồ sơ quản lý dự án, thông tin thành viên và mã nguồn (nếu có) của nhóm phải nằm trọn vẹn bên trong thư mục của nhóm mình. Cấu trúc tổ chức tệp tin yêu cầu như sau:

```text
project-qldacnttt/
├── .gitignore
├── README.md
├── _template_nhom/
│   └── danhsachnhom.md
└── <ten-nhom>-<ten-lop>/
    ├── danhsachnhom.md          # Tệp bắt buộc: Thông tin thành viên, vai trò và phân công
    ├── README.md                # (Tùy chọn) Tổng quan dự án và hướng dẫn đọc tài liệu/chạy demo
    ├── docs/                    # Thư mục chứa hồ sơ quản lý dự án và báo cáo đồ án
    │   ├── 01_project_charter/  # Tôn chỉ dự án (Project Charter), phạm vi dự án
    │   ├── 02_ke_hoach/         # WBS, kế hoạch tiến độ (Gantt/.mpp/.xlsx), chi phí, nhân lực
    │   ├── 03_giam_sat_rui_ro/  # Sổ đăng ký rủi ro (Risk Register), biên bản họp, báo cáo tiến độ
    │   └── baocao_doan.pdf      # Báo cáo tổng kết đồ án và slide thuyết trình
    └── src/                     # (Nếu có) Thư mục chứa mã nguồn sản phẩm/prototype của dự án
        ├── backend/
        ├── frontend/
        └── database/
```

### Yêu cầu bắt buộc đối với tệp tin `danhsachnhom.md`:
- Tệp tin phải được đặt trực tiếp tại cấp cao nhất của thư mục nhóm: `<ten-nhom>-<ten-lop>/danhsachnhom.md`.
- Sử dụng mẫu có sẵn tại thư mục `_template_nhom/danhsachnhom.md`.
- Nội dung tệp tin phải bao gồm đầy đủ:
  - Thông tin tên đề tài/dự án, lớp học phần, giảng viên hướng dẫn.
  - Bảng danh sách thành viên: Số thứ tự, Họ và tên, Mã sinh viên, Lớp sinh hoạt, Vai trò trong dự án (PM / BA / Tech Lead / Dev / QA...), Nhiệm vụ phân công, Tỷ lệ đóng góp (%), Email.
  - Danh mục các tài liệu/sản phẩm bàn giao (Deliverables) và hướng dẫn cài đặt, thực thi mã nguồn (nếu dự án có phần mềm minh họa).

---

## 4. Quy Định Về Quản Lý Tài Liệu, Mã Nguồn Và Tệp Tin

1. **Phạm vi thao tác:**
   - Mỗi nhóm chỉ được phép thêm mới, chỉnh sửa các tệp tin nằm trong thư mục của nhóm mình (`<ten-nhom>-<ten-lop>/`).
   - Nghiêm cấm chỉnh sửa, đổi tên hoặc xóa các tệp tin, thư mục của các nhóm khác.
   - Không chỉnh sửa tệp tin gốc của kho lưu trữ (`README.md`, `.gitignore`, `_template_nhom/`), trừ trường hợp có thông báo từ giảng viên.

2. **Các tệp tin tuyệt đối không đưa lên kho lưu trữ (đã được cấu hình trong `.gitignore`):**
   - Thư mục thư viện, gói phụ thuộc: `node_modules/`, `venv/`, `env/`, `.venv/`, `vendor/`, `packages/`.
   - Tệp tin cấu hình bảo mật cục bộ: `.env`, `.env.local`, tệp chứa mật khẩu, API key cá nhân.
   - Thư mục biên dịch và tệp nhị phân: `dist/`, `build/`, `bin/`, `obj/`, `target/`, `out/`, `*.exe`, `*.dll`.
   - Tệp bộ nhớ tạm của IDE/OS/Office: `.vscode/`, `.idea/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `Thumbs.db`, `~$*` (tệp khóa tạm của Microsoft Office).
   - Tệp nén dung lượng lớn: `*.zip`, `*.rar`, `*.tar.gz`, `*.7z` (nếu cần chia sẻ tệp tài nguyên dung lượng lớn như video demo, hãy tải lên Google Drive/OneDrive và đính kèm liên kết trong tài liệu).

---

## 5. Hướng Dẫn Cấu Hình Và Tham Gia Dự Án Dành Cho Sinh Viên

Mọi sinh viên trước khi thực hiện thao tác trên kho lưu trữ cần hoàn tất các bước chuẩn bị sau:

### 5.1. Chuẩn bị tài khoản GitHub
- Mỗi sinh viên cần có một tài khoản GitHub cá nhân đang hoạt động.
- Gửi tài khoản GitHub (Username) cho nhóm trưởng để được thêm làm Collaborator của kho Fork nhóm (xem mục 2.3).

### 5.2. Cấu hình định danh tác giả trên máy cục bộ
Để lịch sử commit ghi nhận chính xác danh tính và mức độ đóng góp của từng sinh viên, mở Terminal / Git Bash và thiết lập:
```bash
git config --global user.name "Họ và Tên Sinh Viên"
git config --global user.email "email_sinh_vien@example.com"
```
*Lưu ý:* `email_sinh_vien@example.com` phải trùng khớp với email đã đăng ký trên tài khoản GitHub.

### 5.3. Lấy kho lưu trữ dự án về máy cục bộ
- **Nhóm trưởng:** thực hiện theo mục 2.3 (Fork, clone kho Fork, thêm `upstream`).
- **Thành viên:** clone kho Fork của nhóm trưởng sau khi chấp nhận lời mời Collaborator:
```bash
git clone https://github.com/<github-nhom-truong>/project-qldacnttt.git
cd project-qldacnttt
git checkout --track origin/<ten-nhom>-<ten-lop>
```

---

## 6. Quy Chuẩn Commit Và Push Vào Đúng Thư Mục Nhóm

Để đảm bảo không ảnh hưởng đến dữ liệu của nhóm khác và giữ cấu trúc kho lưu trữ chuẩn xác, sinh viên phải tuân thủ nghiêm ngặt quy trình dưới đây.

### 6.1. Quy tắc an toàn bắt buộc khi thao tác tệp
- **Chỉ làm việc bên trong thư mục nhóm:** Mọi tệp tin mới tạo hoặc sửa đổi bắt buộc phải nằm trong đường dẫn `<ten-nhom>-<ten-lop>/`.
- **Không sử dụng lệnh `git add .` ở thư mục gốc:** Thao tác này dễ vô tình đưa cả các tệp ngoài ý muốn hoặc tệp của nhóm khác vào commit.
- **Luôn chỉ định cụ thể thư mục nhóm khi `git add`:**
  ```bash
  git add <ten-nhom>-<ten-lop>/
  ```

### 6.2. Trình tự các bước thực hiện commit và push

#### Bước 1: Chuyển sang nhánh riêng của nhóm và đồng bộ mới nhất
```bash
git checkout <ten-nhom>-<ten-lop>
git pull origin <ten-nhom>-<ten-lop>   # origin = kho Fork của nhóm
```

#### Bước 2: Tạo thư mục nhóm và sao chép biểu mẫu danh sách (nếu chưa có)
Nếu nhóm chưa có thư mục trên kho lưu trữ:
1. Tạo thư mục:
   ```bash
   mkdir nhom01-65cntt1
   ```
2. Sao chép tệp `danhsachnhom.md` từ thư mục mẫu:
   - Trên Linux/macOS:
     ```bash
     cp _template_nhom/danhsachnhom.md nhom01-65cntt1/danhsachnhom.md
     ```
   - Trên Windows PowerShell:
     ```powershell
     Copy-Item -Path _template_nhom\danhsachnhom.md -Destination nhom01-65cntt1\danhsachnhom.md
     ```
3. Mở tệp `nhom01-65cntt1/danhsachnhom.md`, điền đầy đủ và chính xác thông tin các thành viên.

#### Bước 3: Thêm tài liệu quản lý dự án và mã nguồn (nếu có) vào thư mục nhóm
Sắp xếp các thư mục `docs/`, `src/` vào đúng vị trí:
```text
nhom01-65cntt1/
├── danhsachnhom.md
├── docs/
└── src/
```

#### Bước 4: Kiểm tra trạng thái tệp tin bằng `git status`
Trước khi đưa tệp vào staging, chạy lệnh kiểm tra:
```bash
git status
```
*Yêu cầu kiểm tra:* Danh sách tệp hiển thị ở mục `Untracked files` hoặc `Changes not staged for commit` bắt buộc chỉ bắt đầu bằng `<ten-nhom>-<ten-lop>/`. Nếu xuất hiện tệp ở ngoài thư mục nhóm, phải di chuyển tệp về đúng vị trí trước khi tiếp tục.

#### Bước 5: Đưa tệp vào khu vực theo dõi (Staging Area)
Chỉ định rõ ràng thư mục nhóm:
```bash
git add nhom01-65cntt1/
```

Kiểm tra lại lần nữa để đảm bảo chỉ có tệp của nhóm được stage:
```bash
git status
```

#### Bước 6: Thực hiện commit
Commit với thông điệp rõ ràng, tuân thủ cấu trúc chuẩn:
```bash
git commit -m "docs(nhom01-65cntt1): bo sung project charter, WBS va danh sach nhom"
```
Cú pháp thông điệp commit: `<loại-thay-đổi>(<ten-nhom>-<ten-lop>): <mô-tả-ngắn-gọn>`
- `docs`: Cập nhật hồ sơ quản lý dự án, báo cáo, tệp `danhsachnhom.md`.
- `feat`: Thêm chức năng mới, mã nguồn mới hoặc tài liệu sản phẩm bàn giao mới.
- `fix`: Chỉnh sửa sai sót tài liệu hoặc sửa lỗi mã nguồn.

#### Bước 7: Đẩy nhánh lên GitHub (Push)
Đẩy nhánh lên kho Fork của nhóm (`origin`):
```bash
git push origin <ten-nhom>-<ten-lop>
```
*Ví dụ:* `git push origin nhom01-65cntt1`

#### Bước 8: Mở Pull Request (PR) từ kho Fork về nhánh `main` của kho gốc khi nộp bài
1. Truy cập kho Fork của nhóm trên GitHub, chọn nhánh `<ten-nhom>-<ten-lop>`.
2. Chọn **Contribute** rồi **Open pull request** (hoặc **Compare & pull request**). Thiết lập:
   - base repository: `oanhcuongdo/project-qldacnttt`, base: `main`.
   - head repository: kho Fork của nhóm, compare: `<ten-nhom>-<ten-lop>`.
3. Kiểm tra mục **Files changed** (Các tệp thay đổi): Đảm bảo 100% đường dẫn tệp đều có tiền tố `<ten-nhom>-<ten-lop>/...`.
4. Đặt tiêu đề Pull Request:
   ```text
   [Nộp bài] <ten-nhom>-<ten-lop> - <Tên đề tài>
   ```
5. Nhấn **Create pull request** để giảng viên đánh giá và phê duyệt.

---

## 7. Xử Lý Các Sự Cố Kỹ Thuật Thường Gặp

### 7.1. Xử lý khi lỡ thêm (add) tệp nhầm ngoài thư mục nhóm
Nếu chạy `git status` và thấy có tệp nằm ngoài thư mục nhóm đã bị đưa vào Staging:
```bash
# Hủy staging tệp bị nhầm
git reset HEAD <duong-dan-tep-bi-nham>

# Di chuyển tệp về đúng thư mục nhóm
mv <duong-dan-tep> <ten-nhom>-<ten-lop>/
```

### 7.2. Xử lý khi bị từ chối push (rejected - non-fast-forward)
Khi có thành viên khác trong nhóm đã đẩy commit lên nhánh trước bạn:
```bash
git pull --rebase origin <ten-nhom>-<ten-lop>
git push origin <ten-nhom>-<ten-lop>
```

### 7.3. Giữ nhánh nhóm luôn cập nhật với nhánh `main` của kho gốc
```bash
git checkout <ten-nhom>-<ten-lop>
git fetch upstream
git merge upstream/main
git push origin <ten-nhom>-<ten-lop>
```

---

## 8. Danh Sách Kiểm Tra Trước Khi Nộp Bài (Checklist)

| STT | Tiêu chí kiểm tra | Yêu cầu kỹ thuật | Trạng thái |
| :-: | :--- | :--- | :-: |
| 1 | Nhánh làm việc riêng | Làm việc 100% trên nhánh riêng `<ten-nhom>-<ten-lop>` của kho Fork, không commit trực tiếp vào `main`. | Bắt buộc |
| 2 | Cú pháp tên thư mục | Đúng định dạng `<ten-nhom>-<ten-lop>`, toàn bộ chữ thường, không dấu, không khoảng trắng. | Bắt buộc |
| 3 | Vị trí tệp tin | 100% tệp tin của nhóm nằm trọn vẹn trong thư mục `<ten-nhom>-<ten-lop>/`. | Bắt buộc |
| 4 | Tệp `danhsachnhom.md` | Có mặt tại thư mục gốc của nhóm, điền đầy đủ thông tin thành viên, vai trò và phân công. | Bắt buộc |
| 5 | Kiểm soát tệp tin rác | Không commit `node_modules/`, `venv/`, `.env`, tệp tạm IDE/Office (`~$*`), tệp nhị phân nén lớn. | Bắt buộc |
| 6 | Lệnh `git add` | Luôn sử dụng `git add <ten-nhom>-<ten-lop>/`, không `git add .` tại thư mục gốc. | Bắt buộc |
| 7 | Tính toàn vẹn nhánh chung | Không sửa đổi, không xóa thư mục hoặc dữ liệu của các nhóm khác. | Bắt buộc |
