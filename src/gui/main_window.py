
from src.simulator import simulate
from src.validator import Validator
from src.data import (
    MachineFileError,
    load_machine,
    machine_from_dict,
    machine_to_dict,
    save_machine,
)

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QGroupBox,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox,
    QFileDialog,
    QPlainTextEdit,
    QAbstractItemView,
    QScrollArea,
    QFrame,
)


class MainWindow(QMainWindow):
    """Main GUI for defining and managing a Mealy Machine."""

    TRANSITION_KEYS = (
        "from",
        "input",
        "to",
        "output",
    )

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mealy Machine Simulator")
        self.setMinimumSize(1100, 750)
        self.resize(1200, 850)

        # Kết quả đang được xem từng bước (None: không ở chế độ từng bước).
        self.step_result = None
        self.step_index = 0
        self.step_total = 0

        self.create_ui()
        self.connect_step_reset()
        self.apply_theme()

    # ==================================================
    # CREATE USER INTERFACE
    # ==================================================

    def create_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        root_layout = QVBoxLayout(central_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        root_layout.addWidget(scroll_area)

        content = QWidget()
        content.setObjectName("content")
        scroll_area.setWidget(content)

        main_layout = QVBoxLayout(content)
        main_layout.setContentsMargins(24, 20, 24, 20)
        main_layout.setSpacing(16)

        # HEADER
        header_layout = QHBoxLayout()
        title_layout = QVBoxLayout()

        title = QLabel("MEALY MACHINE SIMULATOR")
        title.setObjectName("mainTitle")

        subtitle = QLabel(
            "Công cụ khai báo, kiểm tra và mô phỏng máy Mealy"
        )
        subtitle.setObjectName("subtitle")

        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)

        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        self.status_label = QLabel("● Sẵn sàng")
        self.status_label.setObjectName("statusLabel")
        header_layout.addWidget(self.status_label)

        main_layout.addLayout(header_layout)

        # FILE ACTIONS
        file_layout = QHBoxLayout()
        file_layout.setSpacing(10)

        open_button = QPushButton("Mở file JSON")
        open_button.setObjectName("secondaryButton")
        open_button.clicked.connect(self.open_json)

        save_button = QPushButton("Lưu file JSON")
        save_button.setObjectName("secondaryButton")
        save_button.clicked.connect(self.save_json)

        file_layout.addWidget(open_button)
        file_layout.addWidget(save_button)
        file_layout.addStretch()

        main_layout.addLayout(file_layout)

        # MACHINE DEFINITION
        machine_group = QGroupBox("01  |  KHAI BÁO MÁY")
        machine_layout = QFormLayout(machine_group)

        machine_layout.setSpacing(12)
        machine_layout.setContentsMargins(16, 24, 16, 16)

        self.states_input = QLineEdit()
        self.states_input.setPlaceholderText(
            "Ví dụ: q0, q1, q2"
        )

        self.input_alphabet_input = QLineEdit()
        self.input_alphabet_input.setPlaceholderText(
            "Ví dụ: 0, 1"
        )

        self.output_alphabet_input = QLineEdit()
        self.output_alphabet_input.setPlaceholderText(
            "Ví dụ: A, B"
        )

        self.initial_state_input = QLineEdit()
        self.initial_state_input.setPlaceholderText(
            "Ví dụ: q0"
        )

        machine_layout.addRow("Tập trạng thái (Q)", self.states_input)
        machine_layout.addRow(
            "Bảng chữ cái đầu vào (Σ)",
            self.input_alphabet_input,
        )
        machine_layout.addRow(
            "Bảng chữ cái đầu ra (Γ)",
            self.output_alphabet_input,
        )
        machine_layout.addRow(
            "Trạng thái ban đầu (q₀)",
            self.initial_state_input,
        )

        main_layout.addWidget(machine_group)

        # TRANSITION TABLE
        transition_group = QGroupBox("02  |  BẢNG CHUYỂN TRẠNG THÁI")
        transition_layout = QVBoxLayout(transition_group)

        transition_layout.setContentsMargins(16, 24, 16, 16)
        transition_layout.setSpacing(12)

        self.transition_table = QTableWidget(0, 4)
        self.transition_table.setHorizontalHeaderLabels([
            "Từ trạng thái",
            "Đầu vào",
            "Đến trạng thái",
            "Đầu ra",
        ])

        self.configure_table(self.transition_table)
        self.transition_table.setMinimumHeight(190)

        transition_layout.addWidget(self.transition_table)

        transition_buttons = QHBoxLayout()

        add_row_button = QPushButton("+ Thêm chuyển trạng thái")
        add_row_button.setObjectName("secondaryButton")
        add_row_button.clicked.connect(self.add_transition_row)

        remove_row_button = QPushButton("Xóa dòng đã chọn")
        remove_row_button.setObjectName("secondaryButton")
        remove_row_button.clicked.connect(
            self.remove_transition_row
        )

        transition_buttons.addWidget(add_row_button)
        transition_buttons.addWidget(remove_row_button)
        transition_buttons.addStretch()

        transition_layout.addLayout(transition_buttons)
        main_layout.addWidget(transition_group)

        # INPUT STRING
        input_group = QGroupBox("03  |  CHUỖI ĐẦU VÀO")
        input_layout = QVBoxLayout(input_group)
        input_layout.setContentsMargins(16, 24, 16, 16)

        self.input_string = QLineEdit()
        self.input_string.setPlaceholderText(
            "Nhập chuỗi đầu vào, ví dụ: 0101"
        )

        input_layout.addWidget(self.input_string)
        main_layout.addWidget(input_group)

        # ACTION BUTTONS
        action_layout = QHBoxLayout()
        action_layout.setSpacing(12)

        self.validate_button = QPushButton("Kiểm tra")
        self.validate_button.setObjectName("validateButton")
        self.validate_button.setMinimumHeight(42)
        self.validate_button.clicked.connect(
            self.validate_machine
        )

        self.simulate_button = QPushButton("Mô phỏng")
        self.simulate_button.setObjectName("simulateButton")
        self.simulate_button.setMinimumHeight(42)
        self.simulate_button.clicked.connect(
            self.simulate_machine
        )

        self.step_button = QPushButton("Chạy từng bước")
        self.step_button.setObjectName("stepButton")
        self.step_button.setMinimumHeight(42)
        self.step_button.clicked.connect(
            self.simulate_step
        )

        action_layout.addWidget(self.validate_button)
        action_layout.addWidget(self.simulate_button)
        action_layout.addWidget(self.step_button)

        main_layout.addLayout(action_layout)

        # SIMULATION TRACE
        trace_group = QGroupBox("04  |  BẢNG VẾT MÔ PHỎNG")
        trace_layout = QVBoxLayout(trace_group)
        trace_layout.setContentsMargins(16, 24, 16, 16)

        self.trace_table = QTableWidget(0, 5)
        self.trace_table.setHorizontalHeaderLabels([
            "Bước",
            "Trạng thái hiện tại",
            "Đầu vào",
            "Đầu ra",
            "Trạng thái kế tiếp",
        ])

        self.configure_table(self.trace_table)
        self.trace_table.setMinimumHeight(180)

        trace_layout.addWidget(self.trace_table)
        main_layout.addWidget(trace_group)

        # FINAL OUTPUT
        output_group = QGroupBox("05  |  KẾT QUẢ ĐẦU RA")
        output_layout = QVBoxLayout(output_group)
        output_layout.setContentsMargins(16, 24, 16, 16)

        self.output_display = QPlainTextEdit()
        self.output_display.setReadOnly(True)
        self.output_display.setPlaceholderText(
            "Kết quả mô phỏng sẽ hiển thị ở đây..."
        )
        self.output_display.setMaximumHeight(90)

        output_layout.addWidget(self.output_display)
        main_layout.addWidget(output_group)

        main_layout.addStretch()

    # ==================================================
    # TABLE CONFIGURATION
    # ==================================================

    def configure_table(self, table):
        table.setAlternatingRowColors(True)
        table.verticalHeader().setVisible(False)

        table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        table.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )

        table.setEditTriggers(
            QAbstractItemView.EditTrigger.DoubleClicked
            | QAbstractItemView.EditTrigger.EditKeyPressed
            | QAbstractItemView.EditTrigger.AnyKeyPressed
        )

    # ==================================================
    # STATUS AND MESSAGE HELPERS
    # ==================================================

    def set_status(self, message):
        self.status_label.setText(f"● {message}")

    def show_info(self, title, message):
        QMessageBox.information(self, title, message)

    def show_warning(self, title, message):
        QMessageBox.warning(self, title, message)

    def show_error(self, title, message):
        QMessageBox.critical(self, title, message)

    # ==================================================
    # TRANSITION FUNCTIONS
    # ==================================================

    def add_transition_row(self):
        row = self.transition_table.rowCount()
        self.transition_table.insertRow(row)

        for column in range(4):
            self.transition_table.setItem(
                row,
                column,
                QTableWidgetItem(""),
            )

        self.transition_table.setCurrentCell(row, 0)
        self.transition_table.editItem(
            self.transition_table.item(row, 0)
        )

        self.set_status("Đã thêm chuyển trạng thái")

    def remove_transition_row(self):
        row = self.transition_table.currentRow()

        if row < 0:
            self.show_warning(
                "Cảnh báo",
                "Vui lòng chọn dòng chuyển trạng thái cần xóa.",
            )
            return

        self.transition_table.removeRow(row)
        self.set_status("Đã xóa chuyển trạng thái")

    # ==================================================
    # PARSE AND GET MACHINE DATA
    # ==================================================

    @staticmethod
    def parse_symbols(text):
        return [
            symbol.strip()
            for symbol in text.split(",")
            if symbol.strip()
        ]

    def get_machine_data(self):
        """
        Return machine definition using the shared JSON schema.

        input_string is intentionally excluded because it belongs
        to simulation input, not machine definition.
        """

        transitions = []

        for row in range(self.transition_table.rowCount()):
            values = []

            for column in range(4):
                item = self.transition_table.item(row, column)
                values.append(
                    item.text().strip() if item else ""
                )

            transitions.append({
                "from": values[0],
                "input": values[1],
                "to": values[2],
                "output": values[3],
            })

        return {
            "states": self.parse_symbols(
                self.states_input.text()
            ),
            "input_alphabet": self.parse_symbols(
                self.input_alphabet_input.text()
            ),
            "output_alphabet": self.parse_symbols(
                self.output_alphabet_input.text()
            ),
            "start_state": self.initial_state_input.text().strip(),
            "transitions": transitions,
        }

    # ==================================================
    # BASIC GUI VALIDATION
    # ==================================================

    def validate_machine(self):
        """Run formal Mealy-machine validation using TV3."""

        try:
            machine = machine_from_dict(self.get_machine_data())
            report = Validator.validate(machine)
        except Exception as exc:
            self.set_status("Lỗi kiểm tra")
            self.show_error(
                "Lỗi kiểm tra",
                f"Không thể tạo hoặc kiểm tra máy:\n{exc}",
            )
            return False

        if report.errors:
            self.set_status("Kiểm tra không đạt")
            messages = "\n".join(issue.message for issue in report.errors)

            if report.warnings:
                messages += "\n\nCảnh báo:\n" + "\n".join(
                    issue.message for issue in report.warnings
                )

            self.show_error("Máy không hợp lệ", messages)
            return False

        if report.warnings:
            self.set_status("Hợp lệ nhưng có cảnh báo")
            messages = "\n".join(issue.message for issue in report.warnings)
            self.show_warning(
                "Cảnh báo kiểm tra",
                "Máy đã vượt qua kiểm tra hợp lệ, "
                "nhưng chưa đầy đủ:\n\n" + messages,
            )
        else:
            self.set_status("Kiểm tra đạt")
            self.show_info(
                "Kiểm tra thành công",
                "Máy Mealy đã vượt qua tất cả các bước kiểm tra.",
            )

        return True

    # ==================================================
    # SIMULATION
    # ==================================================

    def simulate_machine(self):
        """Mô phỏng toàn bộ chuỗi đầu vào trong một lần."""

        self.reset_stepping()
        self.trace_table.setRowCount(0)
        self.output_display.clear()

        try:
            result = self.run_simulation()
            if result is None:
                return

            # Hiển thị mọi bước đã chạy, kể cả khi dừng giữa chừng.
            for step in result.trace:
                self.append_trace_row(step)

            self.finish_simulation(result)

        except Exception as exc:
            self.show_unexpected_error(exc)

    def simulate_step(self):
        """Mỗi lần bấm nút thực hiện thêm một bước mô phỏng."""

        try:
            if self.step_result is None:
                # Lần bấm đầu tiên: kiểm tra máy và chuẩn bị các bước.
                self.trace_table.setRowCount(0)
                self.output_display.clear()

                result = self.run_simulation()
                if result is None:
                    return

                self.step_result = result
                self.step_index = 0
                self.step_total = len(self.input_string.text().strip())

            result = self.step_result

            added_row = self.step_index < len(result.trace)

            if added_row:
                step = result.trace[self.step_index]
                self.step_index += 1
                self.append_trace_row(step)

                row = self.trace_table.rowCount() - 1
                self.trace_table.selectRow(row)
                self.trace_table.scrollToItem(self.trace_table.item(row, 0))

                output = "".join(
                    item.output_symbol
                    for item in result.trace[:self.step_index]
                )
                self.output_display.setPlainText(
                    f"Đầu ra: {output}\n"
                    f"Trạng thái hiện tại: {step.next_state}"
                )

            # Nếu chuỗi bị dừng giữa chừng, lỗi được báo ở lần bấm kế tiếp.
            if self.step_index < len(result.trace) or (
                added_row and not result.success
            ):
                self.step_button.setText("Bước tiếp theo")
                self.set_status(
                    f"Đã chạy bước {self.step_index}/{self.step_total}"
                )
            else:
                # Hết bước: báo kết quả, lần bấm sau sẽ chạy lại từ đầu.
                self.end_stepping()
                self.finish_simulation(result)

        except Exception as exc:
            self.reset_stepping()
            self.show_unexpected_error(exc)

    def run_simulation(self):
        """Kiểm tra máy rồi mô phỏng; trả về None nếu máy không hợp lệ."""

        machine = machine_from_dict(self.get_machine_data())
        report = Validator.validate(machine)

        if report.errors:
            self.set_status("Không thể mô phỏng")
            messages = "\n".join(issue.message for issue in report.errors)
            self.show_error(
                "Máy Mealy không hợp lệ",
                "Không thể bắt đầu mô phỏng vì máy không hợp lệ:\n\n"
                + messages,
            )
            return None

        if report.warnings:
            warning_messages = "\n".join(
                issue.message for issue in report.warnings
            )
            self.show_warning(
                "Cảnh báo kiểm tra",
                "Máy còn thiếu một số chuyển trạng thái. "
                "Quá trình mô phỏng vẫn tiếp tục và có thể dừng nếu gặp "
                "chuyển trạng thái bị thiếu.\n\n" + warning_messages,
            )

        # Giao diện hiện coi mỗi ký tự là một ký hiệu đầu vào.
        input_symbols = self.input_string.text().strip()
        return simulate(machine, input_symbols)

    def append_trace_row(self, step):
        row = self.trace_table.rowCount()
        self.trace_table.insertRow(row)

        values = [
            step.step,
            step.current_state,
            step.input_symbol,
            step.output_symbol,
            step.next_state,
        ]

        for column, value in enumerate(values):
            self.trace_table.setItem(
                row,
                column,
                QTableWidgetItem(str(value)),
            )

    def finish_simulation(self, result):
        self.output_display.setPlainText(
            f"Đầu ra: {result.output}\n"
            f"Trạng thái cuối: {result.final_state}"
        )

        if result.success:
            self.set_status("Mô phỏng hoàn tất")
            self.show_info(
                "Mô phỏng thành công",
                "Đã mô phỏng xong.\n\n"
                f"Đầu ra: {result.output}\n"
                f"Trạng thái cuối: {result.final_state}",
            )
        else:
            self.set_status("Mô phỏng chưa hoàn tất")
            self.show_error(
                "Mô phỏng thất bại",
                f"{result.error}\n\n"
                f"Đầu ra một phần: {result.output}\n"
                f"Trạng thái hiện tại: {result.final_state}",
            )

    def show_unexpected_error(self, exc):
        self.set_status("Lỗi mô phỏng")
        self.show_error(
            "Lỗi mô phỏng",
            f"Đã xảy ra lỗi ngoài dự kiến:\n{exc}",
        )

    def connect_step_reset(self):
        """Sửa máy hoặc chuỗi đầu vào thì phải chạy từng bước lại từ đầu."""
        for line_edit in (
            self.states_input,
            self.input_alphabet_input,
            self.output_alphabet_input,
            self.initial_state_input,
            self.input_string,
        ):
            line_edit.textChanged.connect(self.reset_stepping)

        self.transition_table.itemChanged.connect(self.reset_stepping)
        model = self.transition_table.model()
        model.rowsInserted.connect(self.reset_stepping)
        model.rowsRemoved.connect(self.reset_stepping)

    def end_stepping(self):
        self.step_result = None
        self.step_button.setText("Chạy từng bước")

    def reset_stepping(self, *_):
        if self.step_result is None:
            return
        self.end_stepping()
        self.trace_table.setRowCount(0)
        self.output_display.clear()
        self.set_status("Sẵn sàng")

    # ==================================================
    # SAVE JSON
    # ==================================================

    def save_json(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Lưu cấu hình máy",
            "",
            "File JSON (*.json)",
        )

        if not file_path:
            return

        if not file_path.lower().endswith(".json"):
            file_path += ".json"

        try:
            machine = machine_from_dict(self.get_machine_data())
            save_machine(machine, file_path)

            self.set_status("Đã lưu file JSON")

            self.show_info(
                "Thành công",
                "Đã lưu cấu hình máy thành công.\n\n"
                f"Đường dẫn: {file_path}",
            )

        except (MachineFileError, OSError, TypeError, ValueError) as error:
            self.set_status("Lỗi lưu file")
            self.show_error(
                "Lỗi lưu file",
                f"Không thể lưu file:\n{error}",
            )

    # ==================================================
    # OPEN JSON
    # ==================================================

    def open_json(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Mở cấu hình máy",
            "",
            "File JSON (*.json)",
        )

        if not file_path:
            return

        try:
            machine = load_machine(file_path)
            data = machine_to_dict(machine)

            # Update machine definition.
            self.states_input.setText(", ".join(data["states"]))
            self.input_alphabet_input.setText(
                ", ".join(data["input_alphabet"])
            )
            self.output_alphabet_input.setText(
                ", ".join(data["output_alphabet"])
            )
            self.initial_state_input.setText(data["start_state"])

            # Input string is separate from machine definition.
            self.input_string.clear()

            # Update transition table.
            self.transition_table.setRowCount(0)

            for transition in data["transitions"]:
                row = self.transition_table.rowCount()
                self.transition_table.insertRow(row)

                for column, key in enumerate(self.TRANSITION_KEYS):
                    self.transition_table.setItem(
                        row,
                        column,
                        QTableWidgetItem(transition[key]),
                    )

            # Clear old simulation results.
            self.trace_table.setRowCount(0)
            self.output_display.clear()

            self.set_status("Đã mở file JSON")

            self.show_info(
                "Thành công",
                "Đã mở cấu hình máy thành công.",
            )

        except MachineFileError as error:
            self.set_status("Lỗi đọc file JSON")
            self.show_error(
                "Lỗi mở file",
                f"Không thể mở file JSON:\n\n{error}",
            )

        except (OSError, ValueError, TypeError) as error:
            self.set_status("Lỗi đọc file JSON")
            self.show_error(
                "Lỗi mở file",
                f"Không thể mở file JSON:\n\n{error}",
            )

    # ==================================================
    # DARK THEME
    # ==================================================

    def apply_theme(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #0F172A;
            }

            QWidget {
                color: #E2E8F0;
                font-family: "Segoe UI";
                font-size: 10pt;
            }

            QLabel {
                color: #CBD5E1;
            }

            QLabel#mainTitle {
                color: #F8FAFC;
                font-size: 23pt;
                font-weight: bold;
            }

            QLabel#subtitle {
                color: #94A3B8;
                font-size: 10pt;
            }

            QLabel#statusLabel {
                color: #67E8F9;
                font-weight: bold;
            }

            QGroupBox {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 10px;
                margin-top: 15px;
                padding: 12px;
                font-weight: bold;
                color: #67E8F9;
            }

            QGroupBox::title {
                subcontrol-origin: margin;
                left: 14px;
                padding: 0 6px;
            }

            QLineEdit {
                background-color: #0F172A;
                border: 1px solid #334155;
                border-radius: 6px;
                padding: 9px;
                color: #F8FAFC;
                selection-background-color: #0E7490;
            }

            QLineEdit:focus {
                border: 1px solid #22D3EE;
            }

            QPlainTextEdit {
                background-color: #0F172A;
                border: 1px solid #334155;
                border-radius: 6px;
                padding: 9px;
                color: #F8FAFC;
            }

            QTableWidget {
                background-color: #0F172A;
                alternate-background-color: #172338;
                border: 1px solid #334155;
                border-radius: 6px;
                gridline-color: #334155;
                selection-background-color: #164E63;
                selection-color: #FFFFFF;
            }

            QTableWidget::item {
                padding: 7px;
            }

            QHeaderView::section {
                background-color: #263449;
                color: #67E8F9;
                padding: 10px;
                border: none;
                border-bottom: 1px solid #334155;
                font-weight: bold;
            }

            QPushButton {
                background-color: #334155;
                color: #F8FAFC;
                border: none;
                border-radius: 6px;
                padding: 10px 16px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #475569;
            }

            QPushButton:pressed {
                background-color: #1E293B;
            }

            QPushButton#secondaryButton {
                background-color: #334155;
            }

            QPushButton#validateButton {
                background-color: #0E7490;
            }

            QPushButton#validateButton:hover {
                background-color: #0891B2;
            }

            QPushButton#simulateButton {
                background-color: #2563EB;
            }

            QPushButton#simulateButton:hover {
                background-color: #3B82F6;
            }

            QPushButton#stepButton {
                background-color: #7C3AED;
            }

            QPushButton#stepButton:hover {
                background-color: #8B5CF6;
            }

            QWidget#content {
                background-color: #0F172A;
            }

            QScrollArea {
                border: none;
                background-color: #0F172A;
            }

            QScrollBar:vertical {
                background-color: #0F172A;
                width: 10px;
                margin: 0;
            }

            QScrollBar::handle:vertical {
                background-color: #475569;
                border-radius: 4px;
                min-height: 25px;
            }

            QScrollBar::handle:vertical:hover {
                background-color: #64748B;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }

            QMessageBox {
                background-color: #1E293B;
            }
        """)
