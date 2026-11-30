
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QInputDialog,
)

from ..models import IncidentFilters, Priority, Status
from ..services import IncidentService, IncidentValidationError
from .ui_kev_mainwindow import Ui_MainWindow


class MainWindow(QMainWindow):
    def __init__(self, service: IncidentService) -> None:
        super().__init__()

        self.service = service
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.stackedWidget.setCurrentWidget(self.ui.page)

        self.setWindowTitle("Gestor de incidencias")
        self.search_text = ""
        self.incidents = []

        # Cargar estados y prioridades
        self.ui.comboBox.clear()
        for status in Status:
            self.ui.comboBox.addItem(status.value, status)

        self.ui.comboBox_2.clear()
        for priority in Priority:
            self.ui.comboBox_2.addItem(priority.value, priority)

        # Tabla para mostrar las incidencias
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Nombre", "Estado", "Prioridad", "Responsable"]
        )
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.horizontalHeader().setStretchLastSection(True)

        layout = QVBoxLayout(self.ui.page_2)
        layout.addWidget(self.table)

        # Conectar botones
        # self.ui.pushButton_3.clicked.connect(self.show_incidents)
        self.ui.pushButton_2.clicked.connect(self.show_create)
        # self.ui.pushButton.clicked.connect(self.filter_incidents)
        self.ui.pushButton_4.clicked.connect(self.create_incident)
        self.ui.actionCerrar.triggered.connect(self.close)
        self.ui.actionAbrir.triggered.connect(self.show_create)

        self.refresh()

    def show_incidents(self):
        self.refresh()
        self.ui.stackedWidget.setCurrentWidget(self.ui.page_2)

    def show_create(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.page)

    def current_filters(self):
        return IncidentFilters(text=self.search_text)

    def refresh(self):
        self.incidents = self.service.list_incidents(self.current_filters())

        self.table.setRowCount(len(self.incidents))

        for row, incident in enumerate(self.incidents):
            values = [
                incident.id,
                incident.title,
                incident.status.value,
                incident.priority.value,
                incident.assignee or "-",
            ]

            for column, value in enumerate(values):
                self.table.setItem(
                    row, column, QTableWidgetItem(str(value))
                )

        self.statusBar().showMessage(
            f"{len(self.incidents)} incidencias"
        )

    def filter_incidents(self):
        text, accepted = QInputDialog.getText(
            self,
            "Filtrar incidencias",
            "Introduce el nombre o texto que quieres buscar:"
        )

        if accepted:
            self.search_text = text
            self.show_incidents()

    def create_incident(self):
        title = self.ui.lineEdit.text().strip()
        description = self.ui.textEdit.toPlainText().strip()
        status = self.ui.comboBox.currentData()
        priority = self.ui.comboBox_2.currentData()
        due_date = self.ui.dateEdit.date().toString("yyyy-MM-dd")
        category = self.ui.lineEdit_2.text().strip() or "general"
        assignee = self.ui.lineEdit_3.text().strip()

        try:
            incident = self.service.create_incident(
                title=title,
                description=description,
                category=category,
                priority=priority,
                assignee=assignee,
                due_date=due_date,
            )

            if status != Status.OPEN:
                self.service.update_incident(
                    incident.id,
                    status=status
                )

        except IncidentValidationError as exc:
            QMessageBox.warning(self, "Error", str(exc))
            return

        QMessageBox.information(
            self,
            "Correcto",
            "Incidencia creada correctamente."
        )

        self.ui.lineEdit.clear()
        self.ui.textEdit.clear()
        self.ui.lineEdit_2.clear()
        self.ui.lineEdit_3.clear()

        self.refresh()
        self.show_incidents()
