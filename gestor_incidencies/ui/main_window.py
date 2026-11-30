from pathlib import Path
from PySide6.QtCore import Qt, QFile, QDate
from PySide6.QtGui import QColor
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import (QWidget, QMainWindow, QTableWidgetItem, QHeaderView,
    QDialog, QFormLayout, QLineEdit, QComboBox, QDialogButtonBox, QMessageBox, QMenu)
from ..models import Priority, Status
from .dialogs import IncidentDialog, PRIORITIES, STATUSES


class MainWindow(QMainWindow):
    def __init__(self, service):
        super().__init__()
        self.service = service
        file = QFile(str(Path(__file__).with_suffix('.ui')))
        file.open(QFile.OpenModeFlag.ReadOnly)
        self.ui = QUiLoader().load(file)
        file.close()
        self.setCentralWidget(self.ui.takeCentralWidget())
        self.setWindowTitle(self.ui.windowTitle())
        self.setStyleSheet(self.ui.styleSheet())
        # Recuperamos los controles del archivo de Designer.
        for name in ('tablaIncidencias', 'btnIncidencias', 'btnNueva', 'btnFiltrar',
                     'btnEditar', 'btnCerrar', 'btnEliminar', 'detalle_id', 'detalle_nombre',
                     'detalle_motivo', 'detalle_estado', 'detalle_prioridad', 'detalle_fecha',
                     'detalle_categoria', 'detalle_responsable'):
            setattr(self, name, self.findChild(QWidget, name))
        self.filters = ('', None, None, '')
        self.incidents = []
        self.table = self.tablaIncidencias
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.table.itemSelectionChanged.connect(self.update_detail)
        self.table.cellDoubleClicked.connect(lambda *_: self.edit_selected())
        self.table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.context_menu)
        self.btnIncidencias.clicked.connect(self.clear_filters)
        self.btnNueva.clicked.connect(self.create_incident)
        self.btnFiltrar.clicked.connect(self.filter_dialog)
        self.btnEditar.clicked.connect(self.edit_selected)
        self.btnCerrar.clicked.connect(self.close_selected)
        self.btnEliminar.clicked.connect(self.delete_selected)
        self.refresh()

    def selected_incident(self):
        row = self.table.currentRow()
        if self.table.selectedItems() and 0 <= row < len(self.incidents):
            return self.incidents[row]
        return None

    def refresh(self, selected_id=None):
        text, status, priority, category = self.filters
        self.incidents = [i for i in self.service.list_incidents()
            if (not text or text.casefold() in ' '.join((i.id, i.title, i.assignee, i.description)).casefold())
            and (status is None or i.status == status)
            and (priority is None or i.priority == priority)
            and (not category or i.category.casefold() == category.casefold())]
        self.table.blockSignals(True)
        self.table.clearContents()
        self.table.setRowCount(len(self.incidents))
        for row, i in enumerate(self.incidents):
            for col, value in enumerate((i.id, i.title, STATUSES[i.status], PRIORITIES[i.priority], i.created_at[:10])):
                item = QTableWidgetItem(value)
                if col == 2:
                    item.setForeground(QColor({Status.OPEN:'#444444', Status.IN_PROGRESS:'#a65b00', Status.BLOCKED:'#b52b2b', Status.CLOSED:'#39752c'}[i.status]))
                self.table.setItem(row, col, item)
        if self.incidents:
            row = next((r for r,i in enumerate(self.incidents) if i.id == selected_id), 0)
            self.table.selectRow(row)
        self.table.blockSignals(False)
        self.statusBar().showMessage(f'{len(self.incidents)} incidencias' if self.incidents else 'Sin resultados')
        self.update_detail()

    def update_detail(self):
        i = self.selected_incident()
        values = (i.id, i.title, STATUSES[i.status], PRIORITIES[i.priority], i.created_at[:10], i.category, i.assignee) if i else ('',)*7
        for name, value in zip(('id','nombre','estado','prioridad','fecha','categoria','responsable'), values):
            getattr(self, 'detalle_'+name).setText(value)
        self.detalle_motivo.setPlainText(i.description if i else '')
        self.btnEditar.setEnabled(i is not None)
        self.btnEliminar.setEnabled(i is not None)
        self.btnCerrar.setEnabled(i is not None and i.status != Status.CLOSED)

    def clear_filters(self):
        self.filters = ('', None, None, '')
        self.refresh()

    def filter_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle('Filtrar incidencias')
        form = QFormLayout(dialog)
        text = QLineEdit(self.filters[0]); text.setPlaceholderText('Nombre, ID o responsable')
        status = QComboBox(); status.addItem('Todos', None)
        priority = QComboBox(); priority.addItem('Todas', None)
        category = QComboBox(); category.addItem('Todas', '')
        for key, value in STATUSES.items(): status.addItem(value, key.value)
        for key, value in PRIORITIES.items(): priority.addItem(value, key.value)
        for value in sorted({i.category for i in self.service.list_incidents()}): category.addItem(value, value)
        for combo, value in zip((status, priority, category), self.filters[1:]):
            combo.setCurrentIndex(max(0, combo.findData(value)))
        for label, widget in [('Buscar',text),('Estado',status),('Prioridad',priority),('Categoría',category)]: form.addRow(label,widget)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText('Aplicar')
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setText('Cancelar')
        clear = buttons.addButton('Limpiar filtros', QDialogButtonBox.ButtonRole.ResetRole)
        def reset():
            text.clear()
            for combo in (status,priority,category): combo.setCurrentIndex(0)
        clear.clicked.connect(reset)
        buttons.accepted.connect(dialog.accept); buttons.rejected.connect(dialog.reject)
        form.addRow(buttons)
        if dialog.exec():
            self.filters = (text.text().strip(), status.currentData(), priority.currentData(), category.currentData())
            self.refresh()

    def create_incident(self):
        page = QUiLoader().load(str(Path(__file__).with_name('create_incident.ui')), self)
        page.setWindowTitle('Gestor de incidencias')
        page.resize(1080, 680)
        for key, value in STATUSES.items():
            page.status_combo.addItem(value, key.value)
        for key, value in PRIORITIES.items():
            page.priority_combo.addItem(value, key.value)
        page.priority_combo.setCurrentIndex(page.priority_combo.findData(Priority.MEDIUM.value))
        page.date_edit.setDate(QDate.currentDate())
        initial = self.creation_payload(page)
        navigation = [None]

        def discard(destination=None):
            if self.creation_payload(page) != initial:
                if QMessageBox.question(page, 'Cancelar', '¿Salir sin guardar?', QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No) != QMessageBox.StandardButton.Yes:
                    return
            navigation[0] = destination
            page.done(0)

        # Escape y el cierre de la ventana también pasan por la confirmación.
        from PySide6.QtCore import QObject, QEvent
        class CloseFilter(QObject):
            def eventFilter(self, obj, event):
                if event.type() == QEvent.Type.Close or (event.type() == QEvent.Type.KeyPress and event.key() == Qt.Key.Key_Escape):
                    discard()
                    return True
                return False
        guard = CloseFilter(page)
        page.installEventFilter(guard)
        page.btnIncidencias.clicked.connect(lambda: discard('list'))
        page.btnFiltrar.clicked.connect(lambda: discard('filter'))
        page.btnNueva.clicked.connect(page.title_edit.setFocus)
        page.btnGuardar.clicked.connect(lambda: self.save_new_incident(page))
        page.title_edit.setFocus()
        page.exec()
        page.removeEventFilter(guard)
        page.deleteLater()
        if navigation[0] == 'list':
            self.clear_filters()
        elif navigation[0] == 'filter':
            self.filter_dialog()

    def creation_payload(self, page):
        return dict(title=page.title_edit.text(), description=page.description_edit.toPlainText(),
                    category=page.category_edit.text(), assignee=page.assignee_edit.text(),
                    priority=page.priority_combo.currentData(), status=page.status_combo.currentData(),
                    created_at=page.date_edit.date().toString('yyyy-MM-dd') + 'T00:00:00+00:00')

    def save_new_incident(self, page):
        payload = self.creation_payload(page)
        fields = [(page.title_edit, payload['title']), (page.description_edit, payload['description']),
                  (page.category_edit, payload['category'])]
        for widget, value in fields:
            widget.setStyleSheet('border: 1px solid red;' if not value.strip() else '')
        if any(not value.strip() for widget, value in fields):
            QMessageBox.warning(page, 'Campos obligatorios', 'Completa el nombre, motivo y categoría.')
            return
        try:
            result = self.service.create_incident(**payload)
        except (ValueError, OSError, KeyError) as error:
            QMessageBox.warning(page, 'Error', str(error))
            return
        self.filters = ('', None, None, '')
        self.refresh(result.id)
        QMessageBox.information(page, 'Incidencia', 'Incidencia guardada correctamente.')
        page.accept()

    def edit_selected(self):
        i = self.selected_incident()
        if i: self.save_dialog(i)

    def save_dialog(self, incident=None):
        dialog = IncidentDialog(self, incident)
        if not dialog.exec(): return
        payload = dialog.payload()
        try:
            if incident:
                result = self.service.update_incident(incident.id, **payload)
            else:
                status = payload.pop('status')
                result = self.service.create_incident(**payload)
                if status != Status.OPEN: result = self.service.change_status(result.id, Status(status))
                self.filters = ('', None, None, '')
            self.refresh(result.id)
            QMessageBox.information(self, 'Incidencia', 'Incidencia guardada correctamente.')
        except (ValueError, OSError, KeyError) as error:
            QMessageBox.warning(self, 'Error', str(error))

    def close_selected(self):
        i = self.selected_incident()
        if i and QMessageBox.question(self, 'Finalizar', f'¿Finalizar {i.id}?') == QMessageBox.StandardButton.Yes:
            try:
                self.service.close_incident(i.id)
                self.refresh(i.id)
            except (ValueError, OSError, KeyError) as error:
                QMessageBox.warning(self, 'Error', str(error))

    def delete_selected(self):
        i = self.selected_incident()
        if i and QMessageBox.question(self, 'Eliminar', f'¿Eliminar {i.id}?', QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No) == QMessageBox.StandardButton.Yes:
            try:
                self.service.delete_incident(i.id)
                self.refresh()
            except (ValueError, OSError, KeyError) as error:
                QMessageBox.warning(self, 'Error', str(error))

    def context_menu(self, pos):
        row = self.table.rowAt(pos.y())
        if row < 0: return
        self.table.selectRow(row)
        menu = QMenu(self)
        menu.addAction('Editar', self.edit_selected)
        menu.addAction('Finalizar', self.close_selected).setEnabled(self.btnCerrar.isEnabled())
        menu.addAction('Eliminar', self.delete_selected)
        menu.exec(self.table.viewport().mapToGlobal(pos))
