from PySide6.QtWidgets import QDialog, QDialogButtonBox, QMessageBox
from ..models import Priority, Status
from .ui_incident_dialog import Ui_IncidentDialog

PRIORITIES = {Priority.LOW:'Baja', Priority.MEDIUM:'Media', Priority.HIGH:'Alta', Priority.CRITICAL:'Crítica'}
STATUSES = {Status.OPEN:'Por iniciar', Status.IN_PROGRESS:'En curso', Status.BLOCKED:'Bloqueada', Status.CLOSED:'Finalizado'}

class IncidentDialog(QDialog, Ui_IncidentDialog):
    def __init__(self, parent=None, incident=None):
        super().__init__(parent)
        self.setupUi(self)
        self.setWindowTitle('Editar incidencia' if incident else 'Crear nueva incidencia')
        for label, text in [(self.title_label,'Nombre *'),(self.description_label,'Motivo *'),(self.category_label,'Categoría *'),(self.priority_label,'Prioridad'),(self.status_label,'Estado'),(self.due_date_label,'Vencimiento'),(self.tags_label,'Etiquetas')]:
            label.setText(text)
        self.buttons.button(QDialogButtonBox.StandardButton.Ok).setText('Guardar')
        self.buttons.button(QDialogButtonBox.StandardButton.Cancel).setText('Cancelar')
        for key, value in PRIORITIES.items(): self.priority_combo.addItem(value,key.value)
        for key, value in STATUSES.items(): self.status_combo.addItem(value,key.value)
        self.priority_combo.setCurrentIndex(self.priority_combo.findData(Priority.MEDIUM.value))
        if incident:
            self.title_edit.setText(incident.title)
            self.description_edit.setPlainText(incident.description)
            self.category_edit.setText(incident.category)
            self.assignee_edit.setText(incident.assignee)
            self.due_date_edit.setText(incident.due_date)
            self.tags_edit.setText(', '.join(incident.tags))
            self.priority_combo.setCurrentIndex(self.priority_combo.findData(incident.priority.value))
            self.status_combo.setCurrentIndex(self.status_combo.findData(incident.status.value))
        self.initial = self.payload()

    def payload(self):
        return dict(title=self.title_edit.text().strip(), description=self.description_edit.toPlainText().strip(), category=self.category_edit.text().strip(), priority=self.priority_combo.currentData(), status=self.status_combo.currentData(), assignee=self.assignee_edit.text().strip(), due_date=self.due_date_edit.text().strip(), tags=[t.strip() for t in self.tags_edit.text().split(',') if t.strip()])

    def accept(self):
        missing = False
        for widget, value in [(self.title_edit,self.title_edit.text()),(self.description_edit,self.description_edit.toPlainText()),(self.category_edit,self.category_edit.text())]:
            widget.setStyleSheet('border: 1px solid red;' if not value.strip() else '')
            missing |= not bool(value.strip())
        if missing:
            QMessageBox.warning(self,'Campos obligatorios','Completa el nombre, motivo y categoría.')
            return
        super().accept()

    def reject(self):
        if self.payload() != self.initial and QMessageBox.question(self,'Cancelar','¿Salir sin guardar los cambios?', QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No) != QMessageBox.StandardButton.Yes:
            return
        super().reject()
