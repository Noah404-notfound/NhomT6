
# NhomT6

## 1. Giới thiệu

Dự án đồ án Nhóm T6.

## 2. Công nghệ sử dụng

| Thành phần | Công nghệ |
|---|---|
| Ngôn ngữ lập trình | Python 3.11.9 |
| Framework giao diện | PySide6 6.12.1 |
| Quản lý thư viện | pip |
| Môi trường ảo | venv |
| Quản lý mã nguồn | Git và GitHub |

## 3. Yêu cầu môi trường

- Git
- Python 3.11.x
- pip

## 4. Hướng dẫn cài đặt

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

Nếu PowerShell chặn script:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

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
│   ├── simulator/
│   └── validator/
├── tests/
├── .gitignore
├── requirements.txt
├── requirements-lock.txt
└── README.md
```

## 6. Chạy chương trình

Lệnh chạy ứng dụng chính thức sẽ được cập nhật sau khi hoàn thiện và tích hợp các module.

## 7. Quản lý thư viện

- `requirements.txt`: khai báo thư viện chính.
- `requirements-lock.txt`: lưu phiên bản các package đã cài đặt.
- Khi bổ sung thư viện, cần cập nhật dependency tương ứng.

## 8. Lưu ý

- Không commit thư mục `.venv/` lên GitHub.
- Kích hoạt môi trường ảo trước khi cài đặt hoặc chạy chương trình.
- Sử dụng Python 3.11.x để thống nhất môi trường phát triển.
