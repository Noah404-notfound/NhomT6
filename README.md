# NhomT6 – Mealy Machine Simulator

Ứng dụng mô phỏng máy Mealy được xây dựng bằng Python và PySide6, cung cấp giao diện đồ họa để khai báo máy, quản lý bảng chuyển trạng thái, kiểm tra dữ liệu và mô phỏng chuỗi đầu vào.

## 1. Giới thiệu

Mealy Machine là một mô hình máy trạng thái hữu hạn, trong đó đầu ra được xác định bởi trạng thái hiện tại và ký hiệu đầu vào.

Dự án xây dựng ứng dụng hỗ trợ:

- Khai báo tập trạng thái và bảng chữ cái.
- Thiết lập trạng thái ban đầu.
- Khai báo các chuyển trạng thái và ký hiệu đầu ra.
- Kiểm tra tính hợp lệ của máy Mealy.
- Mô phỏng chuỗi đầu vào.
- Hiển thị kết quả và quá trình chuyển trạng thái (Simulation Trace).
- Lưu và mở cấu hình máy Mealy bằng JSON.

## 2. Công nghệ sử dụng

| Thành phần | Công nghệ |
|---|---|
| Ngôn ngữ lập trình | Python 3.11.9 |
| Giao diện đồ họa | PySide6 6.12.1 |
| Định dạng dữ liệu | JSON |
| Kiểm thử | unittest |
| Quản lý mã nguồn | Git và GitHub |

## 3. Cấu trúc dự án

```text
NhomT6/
│
├── src/
│   ├── gui/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── main_window.py
│   │
│   ├── data/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── machine_io.py
│   │
│   ├── validator/
│   │
│   └── simulator/
│
├── tests/
│   ├── test_gui_validation.py
│   ├── test_pyside.py
│   └── ...
│
├── examples/
│   └── mealy_sample.json
│
├── docs/
│   └── test_report_tv5.md
│
├── requirements.txt
├── requirements-lock.txt
├── .gitignore
└── README.md
```

### Mô tả các thành phần

- `src/gui/`: Xây dựng giao diện người dùng bằng PySide6.
- `src/data/`: Định nghĩa cấu trúc dữ liệu máy Mealy và xử lý đọc/ghi JSON.
- `src/validator/`: Kiểm tra tính hợp lệ của máy Mealy.
- `src/simulator/`: Thực hiện mô phỏng máy Mealy.
- `tests/`: Chứa các chương trình kiểm thử.
- `examples/`: Chứa dữ liệu máy Mealy mẫu.
- `docs/`: Chứa tài liệu và báo cáo kiểm thử.

## 4. Yêu cầu hệ thống

Trước khi cài đặt, cần chuẩn bị:

- Python 3.11.x.
- pip.
- Git (nếu clone dự án từ GitHub).
- Hệ điều hành Windows, Linux hoặc macOS có môi trường hỗ trợ giao diện Qt.

Kiểm tra phiên bản Python:

```powershell
python --version
```

## 5. Cài đặt

### 5.1. Clone dự án

```powershell
git clone https://github.com/Noah404-notfound/NhomT6.git
cd NhomT6
```

### 5.2. Tạo môi trường ảo

```powershell
python -m venv .venv
```

### 5.3. Kích hoạt môi trường ảo

Trên Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Nếu PowerShell không cho phép chạy script kích hoạt, có thể sử dụng trực tiếp Python trong môi trường ảo ở các bước tiếp theo mà không cần kích hoạt.

### 5.4. Cài đặt thư viện

Sử dụng file requirements:

```powershell
python -m pip install -r requirements.txt
```

Nếu cần cài đặt theo phiên bản đã khóa:

```powershell
python -m pip install -r requirements-lock.txt
```

## 6. Chạy chương trình

**Lưu ý:** Thực hiện lệnh từ thư mục gốc của repository.

Khởi chạy bằng Python:

```powershell
python -m src.gui.main
```

Hoặc sử dụng trực tiếp Python trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe -m src.gui.main
```

Không chạy trực tiếp `src/gui/main.py` vì chương trình sử dụng relative import trong package `src.gui`.

## 7. Chức năng giao diện

Ứng dụng cung cấp các chức năng chính:

### 7.1. Khai báo máy Mealy

- Nhập tập trạng thái (Q).
- Nhập bảng chữ cái đầu vào (Σ).
- Nhập bảng chữ cái đầu ra (Γ).
- Thiết lập trạng thái ban đầu (q0).
- Khai báo các chuyển trạng thái.

### 7.2. Quản lý bảng chuyển trạng thái

- Thêm dòng chuyển trạng thái.
- Xóa dòng chuyển trạng thái.
- Khai báo trạng thái nguồn.
- Khai báo ký hiệu đầu vào.
- Khai báo trạng thái đích.
- Khai báo ký hiệu đầu ra.

### 7.3. Kiểm tra dữ liệu

Chức năng Validate thực hiện kiểm tra dữ liệu máy Mealy trước khi mô phỏng.

### 7.4. Mô phỏng

- Nhập chuỗi đầu vào.
- Thực hiện mô phỏng máy Mealy.
- Hiển thị kết quả đầu ra.
- Hiển thị trạng thái cuối cùng.
- Hiển thị bảng truy vết các bước chuyển trạng thái.

### 7.5. Lưu và mở JSON

- Lưu cấu hình máy Mealy thành file JSON.
- Mở cấu hình máy Mealy từ file JSON.

## 8. Định dạng dữ liệu JSON

Dữ liệu máy Mealy được lưu theo schema thống nhất của module Data.

### 8.1. Cấu trúc JSON

Ví dụ:

```json
{
  "states": [
    "q0",
    "q1"
  ],
  "input_alphabet": [
    "0",
    "1"
  ],
  "output_alphabet": [
    "A",
    "B"
  ],
  "start_state": "q0",
  "transitions": [
    {
      "from": "q0",
      "input": "0",
      "to": "q1",
      "output": "A"
    },
    {
      "from": "q0",
      "input": "1",
      "to": "q0",
      "output": "B"
    }
  ]
}
```

### 8.2. Giải thích các trường

| Trường | Ý nghĩa |
|---|---|
| `states` | Danh sách trạng thái của máy (Q). |
| `input_alphabet` | Bảng chữ cái đầu vào (Σ). |
| `output_alphabet` | Bảng chữ cái đầu ra (Γ). |
| `start_state` | Trạng thái ban đầu (q0). |
| `transitions` | Danh sách các chuyển trạng thái. |
| `from` | Trạng thái nguồn của chuyển trạng thái. |
| `input` | Ký hiệu đầu vào. |
| `to` | Trạng thái đích. |
| `output` | Ký hiệu đầu ra tương ứng. |

### 8.3. Lưu ý về dữ liệu JSON

- Các trường bắt buộc phải có đúng tên và kiểu dữ liệu theo schema.
- `transitions` là danh sách các đối tượng chuyển trạng thái.
- Mỗi đối tượng trong `transitions` phải có đủ bốn trường `from`, `input`, `to`, `output`.
- Chuỗi đầu vào được nhập riêng trên giao diện khi thực hiện mô phỏng.
- Trường `input_string` không thuộc cấu trúc JSON lưu máy Mealy.
- Việc kiểm tra định dạng JSON được thực hiện bởi module Data; việc kiểm tra ngữ nghĩa thuộc trách nhiệm của Validator.

## 9. Kiểm thử

Dự án sử dụng thư viện `unittest` để kiểm thử.

### 9.1. Chạy toàn bộ bộ kiểm thử

Từ thư mục gốc dự án:

```powershell
python -m unittest discover -s tests -v
```

Hoặc sử dụng Python trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

### 9.2. Nội dung kiểm thử

Các nhóm kiểm thử hiện có bao gồm:

- Kiểm tra cấu trúc dữ liệu và thao tác với JSON.
- Kiểm tra chức năng mô phỏng.
- Kiểm tra khởi tạo giao diện PySide6.
- Kiểm tra một số trường hợp validation và schema dữ liệu.

Chi tiết kết quả kiểm thử được trình bày trong thư mục `docs/`.

## 10. Quản lý thư viện và dependency

- `requirements.txt`: Khai báo các thư viện cần thiết cho dự án.
- `requirements-lock.txt`: Lưu phiên bản cụ thể của các package và thành phần liên quan.
- `.gitignore`: Loại trừ các file và thư mục không cần đưa vào Git, chẳng hạn môi trường ảo `.venv/`.

Khi bổ sung hoặc thay đổi thư viện, cần cập nhật dependency tương ứng để các thành viên có thể thiết lập môi trường thống nhất.

## 11. Quy trình phát triển

Dự án sử dụng Git và GitHub để quản lý mã nguồn.

Quy trình làm việc cơ bản:

1. Tạo hoặc chuyển sang branch phụ trách chức năng.
2. Thực hiện thay đổi trong phạm vi được phân công.
3. Chạy kiểm thử trước khi commit.
4. Kiểm tra thay đổi bằng `git diff`.
5. Commit với nội dung mô tả rõ ràng.
6. Push branch lên GitHub.
7. Tích hợp các chức năng sau khi kiểm tra tính tương thích.

## 12. Tài liệu liên quan

Các tài liệu bổ sung được lưu trong thư mục `docs/`, bao gồm báo cáo kiểm thử và các tài liệu phục vụ quá trình phát triển dự án.
