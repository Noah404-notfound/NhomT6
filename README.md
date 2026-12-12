# NhomT6 – Mealy Machine Simulator

## 1. Giới thiệu

NhomT6 là dự án đồ án nhóm được phát triển bằng Python, sử dụng PySide6 để xây dựng giao diện đồ họa.

Dự án hướng đến việc xây dựng ứng dụng hỗ trợ khai báo, kiểm tra và mô phỏng máy Mealy (Mealy Machine).

## 2. Công nghệ sử dụng

| Thành phần | Công nghệ |
|---|---|
| Ngôn ngữ lập trình | Python 3.11.9 |
| Framework giao diện | PySide6 6.12.1 |
| Quản lý thư viện | pip |
| Môi trường ảo | venv |
| Quản lý mã nguồn | Git và GitHub |

## 3. Yêu cầu môi trường

- Windows 10/11
- Python 3.11.x
- Git
- pip

## 4. Cài đặt dự án

### Bước 1: Clone repository

```bash
git clone https://github.com/Noah404-notfound/NhomT6.git
cd NhomT6
```

### Bước 2: Tạo môi trường ảo

```powershell
python -m venv .venv
```

### Bước 3: Kích hoạt môi trường ảo

```powershell
.\.venv\Scripts\Activate.ps1
```

Nếu PowerShell chặn thực thi script:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Sau đó kích hoạt lại môi trường ảo.

### Bước 4: Cài đặt thư viện

```powershell
python -m pip install -r requirements.txt
```

### Bước 5: Kiểm tra PySide6

```powershell
python -c "from PySide6.QtWidgets import QApplication, QWidget; print('PySide6 OK')"
```

## 5. Cấu trúc thư mục

```text
NhomT6/
├── docs/
├── examples/
├── src/
│   ├── data/
│   ├── gui/
│   │   ├── main.py
│   │   └── main_window.py
│   ├── simulator/
│   └── validator/
├── tests/
├── .gitignore
├── requirements.txt
├── requirements-lock.txt
└── README.md
```

## 6. Chạy chương trình

Sau khi cài đặt thư viện và kích hoạt môi trường ảo, chạy:

```powershell
python src\gui\main.py
```

Hoặc sử dụng trực tiếp Python trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe src\gui\main.py
```

## 7. Chức năng giao diện

Các chức năng giao diện hiện có:

- Khai báo tập trạng thái (Q).
- Khai báo bảng chữ cái đầu vào (Σ).
- Khai báo bảng chữ cái đầu ra (Γ).
- Khai báo trạng thái ban đầu (q0).
- Thêm và xóa các dòng chuyển trạng thái.
- Nhập chuỗi đầu vào.
- Lưu dữ liệu máy Mealy thành file JSON.
- Mở dữ liệu máy Mealy từ file JSON.
- Hiển thị bảng Trace và kết quả đầu ra trên giao diện.

Lưu ý: Việc tích hợp và kiểm thử đầy đủ các module Validator và Simulator cần được xác nhận riêng.

## 8. Định dạng dữ liệu JSON

Dữ liệu máy Mealy được lưu theo cấu trúc:

```json
{
    "states": ["q0", "q1"],
    "input_alphabet": ["0", "1"],
    "output_alphabet": ["A", "B"],
    "initial_state": "q0",
    "transitions": [
        {
            "current_state": "q0",
            "input": "0",
            "next_state": "q1",
            "output": "A"
        }
    ],
    "input_string": "0101"
}
```

Các trường dữ liệu:

- `states`: tập trạng thái.
- `input_alphabet`: bảng chữ cái đầu vào.
- `output_alphabet`: bảng chữ cái đầu ra.
- `initial_state`: trạng thái ban đầu.
- `transitions`: danh sách các chuyển trạng thái và đầu ra.
- `input_string`: chuỗi đầu vào cần mô phỏng.

## 9. Quản lý thư viện

- `requirements.txt`: khai báo các thư viện cần thiết.
- `requirements-lock.txt`: lưu phiên bản cụ thể của các package.
- Khi bổ sung thư viện mới, cần cập nhật danh sách dependency tương ứng.

## 10. Lưu ý

- Không đưa thư mục `.venv/` lên GitHub.
- Không commit các file cache Python như `__pycache__/`.
- Kích hoạt môi trường ảo trước khi cài đặt hoặc chạy chương trình.
- Sử dụng đúng phiên bản Python được quy định trong dự án.

## 11. Repository

GitHub: https://github.com/Noah404-notfound/NhomT6
