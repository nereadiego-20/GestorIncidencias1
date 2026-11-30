# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'prova.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QStackedWidget, QStatusBar, QTextEdit,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(806, 616)
        MainWindow.setStyleSheet(u"QWidget#centralwidget { background-color: white; }\n"
"QPushButton { background-color: #0b4fe6; color: white; border-radius: 5px; padding: 6px; font-weight: bold; }\n"
"QPushButton#pushButton_2 { background-color: white; color: #0b4fe6; border: 2px solid #0b4fe6; }\n"
"QLineEdit, QTextEdit, QComboBox, QDateEdit { border: 1px solid #cccccc; border-radius: 4px; padding: 4px; }")
        self.actionAbrir = QAction(MainWindow)
        self.actionAbrir.setObjectName(u"actionAbrir")
        icon = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.ContactNew))
        self.actionAbrir.setIcon(icon)
        self.actionCerrar = QAction(MainWindow)
        self.actionCerrar.setObjectName(u"actionCerrar")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_2 = QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pushButton_3 = QPushButton(self.centralwidget)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.horizontalLayout.addWidget(self.pushButton_3)

        self.pushButton_2 = QPushButton(self.centralwidget)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.horizontalLayout.addWidget(self.pushButton_2)

        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")

        self.horizontalLayout.addWidget(self.pushButton)


        self.gridLayout_2.addLayout(self.horizontalLayout, 0, 0, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.gridLayout = QGridLayout(self.page)
        self.gridLayout.setObjectName(u"gridLayout")
        self.frame = QFrame(self.page)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)

        self.gridLayout.addWidget(self.frame, 0, 0, 10, 4)

        self.label = QLabel(self.page)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"background-color: #bfd7fe;\n"
"color: #1e293b;\n"
"font-weight: bold;\n"
"padding: 12px;\n"
"border-bottom: 1px solid #a5c4fc;")

        self.gridLayout.addWidget(self.label, 1, 1, 1, 2)

        self.lineEdit = QLineEdit(self.page)
        self.lineEdit.setObjectName(u"lineEdit")

        self.gridLayout.addWidget(self.lineEdit, 1, 3, 1, 1)

        self.label_2 = QLabel(self.page)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"background-color: #bfd7fe;\n"
"color: #1e293b;\n"
"font-weight: bold;\n"
"padding: 12px;\n"
"border-bottom: 1px solid #a5c4fc;")

        self.gridLayout.addWidget(self.label_2, 2, 1, 1, 2)

        self.textEdit = QTextEdit(self.page)
        self.textEdit.setObjectName(u"textEdit")

        self.gridLayout.addWidget(self.textEdit, 2, 3, 1, 1)

        self.label_3 = QLabel(self.page)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"background-color: #bfd7fe;\n"
"color: #1e293b;\n"
"font-weight: bold;\n"
"padding: 12px;\n"
"border-bottom: 1px solid #a5c4fc;")

        self.gridLayout.addWidget(self.label_3, 3, 1, 1, 2)

        self.comboBox = QComboBox(self.page)
        self.comboBox.setObjectName(u"comboBox")

        self.gridLayout.addWidget(self.comboBox, 3, 3, 1, 1)

        self.comboBox_2 = QComboBox(self.page)
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.gridLayout.addWidget(self.comboBox_2, 4, 3, 2, 1)

        self.label_4 = QLabel(self.page)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"background-color: #bfd7fe;\n"
"color: #1e293b;\n"
"font-weight: bold;\n"
"padding: 12px;\n"
"border-bottom: 1px solid #a5c4fc;")

        self.gridLayout.addWidget(self.label_4, 5, 1, 1, 2)

        self.label_5 = QLabel(self.page)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setStyleSheet(u"background-color: #bfd7fe;\n"
"color: #1e293b;\n"
"font-weight: bold;\n"
"padding: 12px;\n"
"border-bottom: 1px solid #a5c4fc;")

        self.gridLayout.addWidget(self.label_5, 6, 1, 1, 2)

        self.dateEdit = QDateEdit(self.page)
        self.dateEdit.setObjectName(u"dateEdit")

        self.gridLayout.addWidget(self.dateEdit, 6, 3, 1, 1)

        self.label_6 = QLabel(self.page)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"background-color: #bfd7fe;\n"
"color: #1e293b;\n"
"font-weight: bold;\n"
"padding: 12px;\n"
"border-bottom: 1px solid #a5c4fc;")

        self.gridLayout.addWidget(self.label_6, 7, 1, 1, 2)

        self.lineEdit_2 = QLineEdit(self.page)
        self.lineEdit_2.setObjectName(u"lineEdit_2")

        self.gridLayout.addWidget(self.lineEdit_2, 7, 3, 1, 1)

        self.label_7 = QLabel(self.page)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"background-color: #bfd7fe;\n"
"color: #1e293b;\n"
"font-weight: bold;\n"
"padding: 12px;\n"
"border-bottom: 1px solid #a5c4fc;")

        self.gridLayout.addWidget(self.label_7, 8, 1, 1, 2)

        self.lineEdit_3 = QLineEdit(self.page)
        self.lineEdit_3.setObjectName(u"lineEdit_3")

        self.gridLayout.addWidget(self.lineEdit_3, 8, 3, 1, 1)

        self.pushButton_4 = QPushButton(self.page)
        self.pushButton_4.setObjectName(u"pushButton_4")

        self.gridLayout.addWidget(self.pushButton_4, 9, 2, 1, 2)

        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.stackedWidget.addWidget(self.page_2)

        self.verticalLayout.addWidget(self.stackedWidget)


        self.horizontalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout_2.addLayout(self.horizontalLayout_2, 1, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 806, 22))
        self.menuArchivo = QMenu(self.menubar)
        self.menuArchivo.setObjectName(u"menuArchivo")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuArchivo.menuAction())
        self.menuArchivo.addAction(self.actionAbrir)
        self.menuArchivo.addAction(self.actionCerrar)
        self.menuArchivo.addSeparator()

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionAbrir.setText(QCoreApplication.translate("MainWindow", u"Abrir", None))
#if QT_CONFIG(shortcut)
        self.actionAbrir.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+N", None))
#endif // QT_CONFIG(shortcut)
        self.actionCerrar.setText(QCoreApplication.translate("MainWindow", u"Cerrar", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"Incidencias", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Crear nueva Incidencia", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Filtrar Incidencias", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Nombre de la incidencia", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Motivo de la incidencia", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Estado", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Prioridad", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Fecha", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Categor\u00eda", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Responsable", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"Crear Incidencia", None))
        self.menuArchivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
    # retranslateUi

