
import json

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
    QSizePolicy,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mealy Machine Simulator")
        self.setMinimumSize(1100, 750)
        self.resize(1200, 850)

        self.create_ui()
        self.apply_theme()

    # ==================================================
    # CREATE USER INTERFACE
    # ==================================================

    def create_ui(self):

        # Main window
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        root_layout = QVBoxLayout(central_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # Scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QScrollArea.Shape.NoFrame)

        root_layout.addWidget(scroll_area)

        content = QWidget()
        scroll_area.setWidget(content)

        main_layout = QVBoxLayout(content)
        main_layout.setContentsMargins(24, 20, 24, 20)
        main_layout.setSpacing(16)

        # ==================================================
        # HEADER
        # ==================================================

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

        self.status_label = QLabel("● Ready")
        self.status_label.setObjectName("statusLabel")

        header_layout.addWidget(self.status_label)

        main_layout.addLayout(header_layout)

        # ==================================================
        # FILE ACTIONS
        # ==================================================

        file_layout = QHBoxLayout()
        file_layout.setSpacing(10)

        open_button = QPushButton("Open JSON")
        open_button.setObjectName("secondaryButton")
        open_button.clicked.connect(self.open_json)

        save_button = QPushButton("Save JSON")
        save_button.setObjectName("secondaryButton")
        save_button.clicked.connect(self.save_json)

        file_layout.addWidget(open_button)
        file_layout.addWidget(save_button)
        file_layout.addStretch()

        main_layout.addLayout(file_layout)

        # ==================================================
        # MACHINE DEFINITION
        # ==================================================

        machine_group = QGroupBox("01  |  MACHINE DEFINITION")
        machine_layout = QFormLayout(machine_group)

        machine_layout.setSpacing(12)
        machine_layout.setContentsMargins(16, 24, 16, 16)

        self.states_input = QLineEdit()
        self.states_input.setPlaceholderText("Example: q0, q1, q2")

        self.input_alphabet_input = QLineEdit()
        self.input_alphabet_input.setPlaceholderText("Example: 0, 1")

        self.output_alphabet_input = QLineEdit()
        self.output_alphabet_input.setPlaceholderText("Example: A, B")

        self.initial_state_input = QLineEdit()
        self.initial_state_input.setPlaceholderText("Example: q0")

        machine_layout.addRow("States (Q)", self.states_input)
        machine_layout.addRow(
            "Input Alphabet (Σ)",
            self.input_alphabet_input
        )
        machine_layout.addRow(
            "Output Alphabet (Γ)",
            self.output_alphabet_input
        )
        machine_layout.addRow(
            "Initial State (q₀)",
            self.initial_state_input
        )

        main_layout.addWidget(machine_group)

        # ==================================================
        # TRANSITION TABLE
        # ==================================================

        transition_group = QGroupBox("02  |  TRANSITION TABLE")
        transition_layout = QVBoxLayout(transition_group)

        transition_layout.setContentsMargins(16, 24, 16, 16)
        transition_layout.setSpacing(12)

        self.transition_table = QTableWidget(0, 4)

        self.transition_table.setHorizontalHeaderLabels([
            "Current State",
            "Input",
            "Next State",
            "Output"
        ])

        self.configure_table(self.transition_table)

        self.transition_table.setMinimumHeight(190)

        transition_layout.addWidget(self.transition_table)

        transition_buttons = QHBoxLayout()

        add_row_button = QPushButton("+ Add Transition")
        add_row_button.setObjectName("secondaryButton")
        add_row_button.clicked.connect(self.add_transition_row)

        remove_row_button = QPushButton("Remove Selected")
        remove_row_button.setObjectName("secondaryButton")
        remove_row_button.clicked.connect(
            self.remove_transition_row
        )

        transition_buttons.addWidget(add_row_button)
        transition_buttons.addWidget(remove_row_button)
        transition_buttons.addStretch()

        transition_layout.addLayout(transition_buttons)

        main_layout.addWidget(transition_group)

        # ==================================================
        # INPUT STRING
        # ==================================================

        input_group = QGroupBox("03  |  INPUT STRING")
        input_layout = QVBoxLayout(input_group)

        input_layout.setContentsMargins(16, 24, 16, 16)

        self.input_string = QLineEdit()
        self.input_string.setPlaceholderText(
            "Enter input string, for example: 0101"
        )

        input_layout.addWidget(self.input_string)

        main_layout.addWidget(input_group)

        # ==================================================
        # ACTION BUTTONS
        # ==================================================

        action_layout = QHBoxLayout()
        action_layout.setSpacing(12)

        self.validate_button = QPushButton("Validate")
        self.validate_button.setObjectName("validateButton")
        self.validate_button.setMinimumHeight(42)

        self.simulate_button = QPushButton("Simulate")
        self.simulate_button.setObjectName("simulateButton")
        self.simulate_button.setMinimumHeight(42)

        self.validate_button.clicked.connect(
            self.validate_machine
        )

        self.simulate_button.clicked.connect(
            self.simulate_machine
        )

        action_layout.addWidget(self.validate_button)
        action_layout.addWidget(self.simulate_button)

        main_layout.addLayout(action_layout)

        # ==================================================
        # SIMULATION TRACE
        # ==================================================

        trace_group = QGroupBox("04  |  SIMULATION TRACE")
        trace_layout = QVBoxLayout(trace_group)

        trace_layout.setContentsMargins(16, 24, 16, 16)

        self.trace_table = QTableWidget(0, 5)

        self.trace_table.setHorizontalHeaderLabels([
            "Step",
            "Current State",
            "Input",
            "Output",
            "Next State"
        ])

        self.configure_table(self.trace_table)
        self.trace_table.setMinimumHeight(180)

        trace_layout.addWidget(self.trace_table)

        main_layout.addWidget(trace_group)

        # ==================================================
        # FINAL OUTPUT
        # ==================================================

        output_group = QGroupBox("05  |  FINAL OUTPUT")
        output_layout = QVBoxLayout(output_group)

        output_layout.setContentsMargins(16, 24, 16, 16)

        self.output_display = QPlainTextEdit()
        self.output_display.setReadOnly(True)

        self.output_display.setPlaceholderText(
            "Simulation output will appear here..."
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
    # TRANSITION FUNCTIONS
    # ==================================================

    def add_transition_row(self):

        row = self.transition_table.rowCount()

        self.transition_table.insertRow(row)

        for column in range(4):
            self.transition_table.setItem(
                row,
                column,
                QTableWidgetItem("")
            )

        self.transition_table.setCurrentCell(row, 0)

    def remove_transition_row(self):

        row = self.transition_table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self,
                "Warning",
                "Please select a transition row to remove."
            )
            return

        self.transition_table.removeRow(row)

    # ==================================================
    # GET MACHINE DATA
    # ==================================================

    @staticmethod
    def parse_symbols(text):

        return [
            symbol.strip()
            for symbol in text.split(",")
            if symbol.strip()
        ]

    def get_machine_data(self):

        transitions = []

        for row in range(self.transition_table.rowCount()):

            values = []

            for column in range(4):

                item = self.transition_table.item(row, column)

                values.append(
                    item.text().strip() if item else ""
                )

            transitions.append({
                "current_state": values[0],
                "input": values[1],
                "next_state": values[2],
                "output": values[3]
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

            "initial_state": self.initial_state_input.text().strip(),

            "transitions": transitions,

            "input_string": self.input_string.text().strip()
        }

    # ==================================================
    # VALIDATE
    # ==================================================

    def validate_machine(self):

        data = self.get_machine_data()

        required_fields = [
            ("States (Q)", data["states"]),
            ("Input Alphabet (Σ)", data["input_alphabet"]),
            ("Output Alphabet (Γ)", data["output_alphabet"]),
            ("Initial State", data["initial_state"])
        ]

        for field_name, value in required_fields:

            if not value:

                QMessageBox.warning(
                    self,
                    "Validation Error",
                    f"{field_name} cannot be empty."
                )

                self.status_label.setText("● Validation Error")
                return

        if not data["transitions"]:

            QMessageBox.warning(
                self,
                "Validation Error",
                "Transition table must contain at least one row."
            )

            self.status_label.setText("● Validation Error")
            return

        for index, transition in enumerate(data["transitions"]):

            if not all(transition.values()):

                QMessageBox.warning(
                    self,
                    "Validation Error",
                    f"Transition row {index + 1} has an empty field."
                )

                self.status_label.setText("● Validation Error")
                return

        self.status_label.setText("● Basic Check Passed")

        QMessageBox.information(
            self,
            "Validation",
            "Basic input checks passed.\n\n"
            "Full machine validation will be connected to TV3."
        )

    # ==================================================
    # SIMULATE
    # ==================================================

    def simulate_machine(self):

        self.trace_table.setRowCount(0)
        self.output_display.clear()

        QMessageBox.information(
            self,
            "Simulation",
            "Simulator integration is pending TV4."
        )

    # ==================================================
    # SAVE JSON
    # ==================================================

    def save_json(self):

        data = self.get_machine_data()

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Machine Configuration",
            "",
            "JSON Files (*.json)"
        )

        if not file_path:
            return

        if not file_path.lower().endswith(".json"):
            file_path += ".json"

        try:

            with open(
                file_path,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    data,
                    file,
                    ensure_ascii=False,
                    indent=4
                )

            self.status_label.setText("● JSON Saved")

            QMessageBox.information(
                self,
                "Success",
                "Machine configuration saved successfully."
            )

        except OSError as error:

            QMessageBox.critical(
                self,
                "Save Error",
                f"Could not save file:\n{error}"
            )

    # ==================================================
    # OPEN JSON
    # ==================================================

    def open_json(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Machine Configuration",
            "",
            "JSON Files (*.json)"
        )

        if not file_path:
            return

        try:

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            required_keys = {
                "states",
                "input_alphabet",
                "output_alphabet",
                "initial_state",
                "transitions",
                "input_string"
            }

            if not isinstance(data, dict):
                raise ValueError(
                    "JSON root must be an object."
                )

            if not required_keys.issubset(data):
                raise ValueError(
                    "JSON file is missing required fields."
                )

            list_keys = [
                "states",
                "input_alphabet",
                "output_alphabet",
                "transitions"
            ]

            for key in list_keys:

                if not isinstance(data[key], list):
                    raise ValueError(
                        f"Field '{key}' must be a list."
                    )

            if not isinstance(data["initial_state"], str):
                raise ValueError(
                    "Initial state must be a string."
                )

            if not isinstance(data["input_string"], str):
                raise ValueError(
                    "Input string must be a string."
                )

            for index, transition in enumerate(data["transitions"]):

                if not isinstance(transition, dict):
                    raise ValueError(
                        f"Transition {index + 1} must be an object."
                    )

                transition_keys = {
                    "current_state",
                    "input",
                    "next_state",
                    "output"
                }

                if not transition_keys.issubset(transition):
                    raise ValueError(
                        f"Transition {index + 1} has missing fields."
                    )

            # Update machine definition
            self.states_input.setText(
                ", ".join(data["states"])
            )

            self.input_alphabet_input.setText(
                ", ".join(data["input_alphabet"])
            )

            self.output_alphabet_input.setText(
                ", ".join(data["output_alphabet"])
            )

            self.initial_state_input.setText(
                data["initial_state"]
            )

            self.input_string.setText(
                data["input_string"]
            )

            # Update transition table
            self.transition_table.setRowCount(0)

            for transition in data["transitions"]:

                row = self.transition_table.rowCount()

                self.transition_table.insertRow(row)

                values = [
                    transition["current_state"],
                    transition["input"],
                    transition["next_state"],
                    transition["output"]
                ]

                for column, value in enumerate(values):

                    self.transition_table.setItem(
                        row,
                        column,
                        QTableWidgetItem(str(value))
                    )

            self.trace_table.setRowCount(0)
            self.output_display.clear()

            self.status_label.setText("● JSON Loaded")

            QMessageBox.information(
                self,
                "Success",
                "Machine configuration loaded successfully."
            )

        except (
            OSError,
            json.JSONDecodeError,
            ValueError,
            TypeError
        ) as error:

            QMessageBox.critical(
                self,
                "Open Error",
                f"Could not load JSON file:\n{error}"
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
