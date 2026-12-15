# NhomT6 – Mealy Machine Simulator

Ứng dụng mô phỏng máy Mealy được xây dựng bằng Python và PySide6, cung cấp giao diện đồ họa để khai báo máy, quản lý bảng chuyển trạng thái, kiểm tra dữ liệu và mô phỏng chuỗi đầu vào.

## 1. Giới thiệu

Mealy Machine là mô hình máy trạng thái hữu hạn, trong đó đầu ra được xác định bởi trạng thái hiện tại và ký hiệu đầu vào.

Dự án hỗ trợ:
- Khai báo tập trạng thái và bảng chữ cái.
- Thiết lập trạng thái ban đầu.
- Khai báo các chuyển trạng thái và ký hiệu đầu ra.
- Kiểm tra tính hợp lệ của máy Mealy.
- Mô phỏng chuỗi đầu vào (toàn bộ một lần hoặc từng bước).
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
├── src/
│   ├── gui/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── main_window.py
│   ├── data/
│   ├── validator/
│   └── simulator/
├── tests/
├── examples/
├── jflap/
├── docs/
├── requirements.txt
├── requirements-lock.txt
├── .gitignore
└── README.md
```

### Mô tả các thành phần

- `src/gui/`: Xây dựng giao diện người dùng bằng PySide6.
- `src/data/`: Định nghĩa cấu trúc dữ liệu và xử lý đọc/ghi JSON.
- `src/validator/`: Kiểm tra tính hợp lệ của máy Mealy.
- `src/simulator/`: Thực hiện mô phỏng máy Mealy.
- `tests/`: Chứa các chương trình kiểm thử.
- `examples/`: Chứa dữ liệu máy Mealy mẫu.
- `jflap/`: Chứa máy Mealy mẫu dạng .jff để đối chiếu với JFLAP.
- `docs/`: Chứa tài liệu và báo cáo kiểm thử.

## 4. Yêu cầu hệ thống

Trước khi cài đặt, cần chuẩn bị:

- Python 3.11.x (khuyến nghị Python 3.11.9).
- pip.
- Git (nếu clone dự án từ GitHub).
- Windows, Linux hoặc macOS có môi trường hỗ trợ giao diện Qt.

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

Trên Linux hoặc macOS:

```bash
source .venv/bin/activate
```

Nếu PowerShell không cho phép chạy script kích hoạt, có thể sử dụng trực tiếp Python trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe --version
```

### 5.4. Cài đặt thư viện

Sử dụng file requirements:

```powershell
python -m pip install -r requirements.txt
```

Nếu chưa kích hoạt môi trường ảo (như trường hợp PowerShell chặn `Activate.ps1`), hãy cài trực tiếp vào `.venv`:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Nếu cần cài đặt theo phiên bản đã khóa:

```powershell
python -m pip install -r requirements-lock.txt
```

## 6. Chạy chương trình

**Lưu ý:** Các lệnh dưới đây được thực hiện từ thư mục gốc của repository.

### 6.1. Khởi chạy giao diện

Sử dụng lệnh:

```powershell
python -m src.gui.main
```

Hoặc sử dụng trực tiếp Python trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe -m src.gui.main
```

**Lưu ý về cách chạy:**

Không khuyến nghị chạy trực tiếp:

```powershell
python src/gui/main.py
```

Nguyên nhân: `main.py` sử dụng relative import trong package `src.gui`. Khi chạy file trực tiếp, Python không xác định được package cha nên có thể phát sinh lỗi:

```text
ImportError: attempted relative import with no known parent package
```

Sử dụng `python -m src.gui.main` để Python nhận diện đúng cấu trúc package và xử lý import.

## 7. Chức năng giao diện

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

Chức năng **Kiểm tra** thực hiện kiểm tra tính hợp lệ của dữ liệu máy Mealy trước khi mô phỏng.

### 7.4. Mô phỏng

- Nhập chuỗi đầu vào.
- Thực hiện mô phỏng máy Mealy.
- Hiển thị kết quả đầu ra.
- Hiển thị trạng thái cuối cùng.
- Hiển thị bảng truy vết các bước chuyển trạng thái.

Có hai cách mô phỏng:

- **Mô phỏng:** chạy toàn bộ chuỗi đầu vào trong một lần.
- **Chạy từng bước:** lần bấm đầu kiểm tra máy và chạy bước 1, sau đó nút đổi thành **Bước tiếp theo**. Mỗi lần bấm thêm một dòng vào bảng vết và cập nhật đầu ra, trạng thái hiện tại. Nếu thiếu chuyển trạng thái, lỗi được báo khi chạy đến chỗ thiếu. Sửa máy hoặc chuỗi đầu vào giữa chừng sẽ đặt lại chế độ từng bước.

Lưu ý: Ô `Chuỗi đầu vào` trên giao diện hiện coi mỗi ký tự trong chuỗi là một ký hiệu đầu vào (1 ký tự/bước). Nếu gọi trực tiếp API `simulate(machine, input_symbols)` trong `src.simulator`, hàm hỗ trợ truyền danh sách token nhiều ký tự (`list[str]`).

### 7.5. Lưu và mở JSON

- Lưu cấu hình máy Mealy thành file JSON.
- Mở cấu hình máy Mealy từ file JSON.

#### Nạp file demo

1. Bấm **Mở file JSON**, vào thư mục `examples/` và chọn một file trong bảng dưới.
2. Nhập chuỗi đầu vào.
3. Bấm **Mô phỏng** hoặc **Chạy từng bước**.

| File | Máy | Chuỗi thử | Kết quả mong đợi |
|---|---|---|---|
| `mealy_sample.json` | Phát hiện cạnh lên | `0110100` | `0100100` |
| `mealy_adder.json` | Bộ cộng nhị phân nối tiếp | `dcaa` | `0010` |
| `mealy_parity.json` | Chẵn lẻ tích lũy | `1101` | `1001` |
| `mealy_seq101.json` | Phát hiện chuỗi 101 | `1010111` | `0010100` |
| `mealy_ung_dung.json` | Máy bán nước tự động | `ab` | `xN` |
| `mealy_thieu.json` | Máy thiếu chuyển trạng thái | `01` | Đầu ra một phần `1`, báo lỗi ở bước 2 |

## 8. Định dạng dữ liệu JSON

Dữ liệu máy Mealy được lưu theo schema thống nhất của module Data.

### 8.1. Cấu trúc JSON

Ví dụ:

```json
{
  "states": ["q0", "q1"],
  "input_alphabet": ["0", "1"],
  "output_alphabet": ["A", "B"],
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
| `transitions` | Danh sách chuyển trạng thái. |
| `from` | Trạng thái nguồn. |
| `input` | Ký hiệu đầu vào. |
| `to` | Trạng thái đích. |
| `output` | Ký hiệu đầu ra tương ứng. |

### 8.3. Lưu ý

- Các trường bắt buộc phải có đúng tên và kiểu dữ liệu theo schema.
- Mỗi đối tượng trong `transitions` phải có đủ bốn trường `from`, `input`, `to`, `output`.
- Trường `input_string` không thuộc cấu trúc JSON lưu máy Mealy.
- Việc kiểm tra định dạng JSON được thực hiện bởi module Data; việc kiểm tra ngữ nghĩa thuộc trách nhiệm của Validator.

## 9. Kiểm thử

Dự án sử dụng thư viện `unittest` có sẵn trong Python để kiểm thử tự động.

**Lưu ý:** Thực hiện các lệnh kiểm thử từ thư mục gốc repository.

### 9.1. Chạy toàn bộ bộ kiểm thử

Sử dụng lệnh:

```powershell
python -m unittest discover -s tests -v
```

Hoặc sử dụng Python trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Trong đó:
- `-m unittest`: Chạy framework kiểm thử unittest.
- `discover`: Tự động tìm các file kiểm thử.
- `-s tests`: Chỉ định thư mục chứa các file kiểm thử.
- `-v`: Hiển thị chi tiết tên từng test và kết quả thực hiện.

Các file kiểm thử cần tuân theo quy ước đặt tên `test_*.py` để unittest tự động nhận diện.

### 9.2. Chạy một file kiểm thử cụ thể

Ví dụ, chạy kiểm thử dữ liệu:

```powershell
python -m unittest tests.test_data -v
```

Chạy kiểm thử kiểm tra hợp lệ (Validator):

```powershell
python -m unittest tests.test_validator -v
```

Chạy kiểm thử bộ mô phỏng (Simulator):

```powershell
python -m unittest tests.test_simulator -v
```

Chạy kiểm thử giao diện:

```powershell
python -m unittest tests.test_gui_validation -v
```

Tên module phải tương ứng với tên file kiểm thử thực tế trong thư mục `tests/`.

### 9.3. Chạy kiểm thử khi không kích hoạt môi trường ảo

Có thể sử dụng trực tiếp Python trong `.venv`:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

### 9.4. Kiểm thử giao diện trên môi trường không có màn hình

Một số kiểm thử PySide6 cần sử dụng chế độ Qt offscreen.

Có thể thiết lập biến môi trường trước khi chạy test trên PowerShell:

```powershell
$env:QT_QPA_PLATFORM = "offscreen"
python -m unittest discover -s tests -v
```

Sau khi kiểm thử xong, có thể xóa biến môi trường trong phiên PowerShell:

```powershell
Remove-Item Env:QT_QPA_PLATFORM
```

Lưu ý: Chế độ offscreen chỉ phục vụ kiểm thử giao diện, không dùng để chạy ứng dụng GUI thông thường.

### 9.5. Kết quả kiểm thử

Khi kiểm thử thành công, unittest hiển thị kết quả tương tự:

```text
----------------------------------------------------------------------
Ran N tests in X.XXXs

OK
```

Trong đó:
- `Ran N tests`: Tổng số test được thực thi.
- `OK`: Tất cả test đã thực thi đều thành công.

Nếu xuất hiện `FAILED` hoặc `ERROR`, cần kiểm tra thông báo lỗi tương ứng và xử lý trước khi tích hợp mã nguồn.

### 9.6. Bộ kiểm thử theo đặc tả (Bộ B) và các công cụ kèm theo

Bộ B gồm 57 trường hợp trong `tests/test_cases.json`, chạy bằng:

```powershell
python tests/run_tests.py <nhan_lan_chay>
```

Mỗi lần chạy lưu một file CSV mới trong `tests/results/` (môi trường, commit, kết quả từng case). Các công cụ khác:

```powershell
python tests/compare_jflap.py       # đối chiếu Simulator với JFLAP (thư mục jflap/)
python -m tests.benchmark_time      # đo thời gian mô phỏng theo n và m
```

Kế hoạch kiểm thử nằm ở `docs/KE_HOACH_KIEM_THU.md`. Kiểm chứng yêu cầu phi chức năng (NFR02–NFR04) nằm ở `docs/KIEM_CHUNG_NFR.md` và `tests/test_nfr.py`.

## 10. Quản lý thư viện và dependency

- `requirements.txt`: Khai báo các thư viện cần thiết.
- `requirements-lock.txt`: Lưu phiên bản cụ thể của các package và thành phần liên quan.
- `.gitignore`: Loại trừ các file và thư mục không cần đưa vào Git, chẳng hạn môi trường ảo `.venv/`.

Khi bổ sung hoặc thay đổi thư viện, cần cập nhật dependency tương ứng để các thành viên có thể thiết lập môi trường thống nhất.

## 11. Quy trình phát triển

Dự án sử dụng Git và GitHub để quản lý mã nguồn.

Quy trình làm việc cơ bản:

1. Tạo hoặc chuyển sang branch phụ trách chức năng.
2. Thực hiện thay đổi trong phạm vi được phân công.
3. Chạy toàn bộ kiểm thử.
4. Kiểm tra thay đổi bằng `git diff`.
5. Kiểm tra định dạng bằng `git diff --check`.
6. Commit với nội dung mô tả rõ ràng.
7. Push branch lên GitHub.
8. Tiến hành review và tích hợp sau khi xác nhận tính tương thích.

## 12. Tài liệu liên quan

Các tài liệu bổ sung được lưu trong thư mục `docs/`, bao gồm báo cáo kiểm thử và các tài liệu phục vụ quá trình phát triển dự án.

- [Thư viện sử dụng và phần nhóm tự cài đặt](docs/thu_vien_va_phan_tu_cai_dat.md)
- [Nhật ký lỗi tích hợp](docs/nhat_ky_loi_tich_hop.md)
- [Ảnh chụp các chức năng](docs/ANH_CHUP.md)
