# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'jogo_velha.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QWidget)

class Ui_Jogodavelha(object):
    def setupUi(self, Jogodavelha):
        if not Jogodavelha.objectName():
            Jogodavelha.setObjectName(u"Jogodavelha")
        Jogodavelha.setEnabled(True)
        Jogodavelha.resize(487, 386)
        Jogodavelha.setStyleSheet(u"background-color: rgb(178, 182, 195);")
        self.centralwidget = QWidget(Jogodavelha)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.reiniciar = QPushButton(self.centralwidget)
        self.reiniciar.setObjectName(u"reiniciar")
        self.reiniciar.setEnabled(True)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.reiniciar.sizePolicy().hasHeightForWidth())
        self.reiniciar.setSizePolicy(sizePolicy)
        self.reiniciar.setStyleSheet(u"background-color: rgb(119, 150, 145);")

        self.gridLayout.addWidget(self.reiniciar, 0, 0, 1, 1)

        self.campo1_1 = QPushButton(self.centralwidget)
        self.campo1_1.setObjectName(u"campo1_1")
        self.campo1_1.setEnabled(True)
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.campo1_1.sizePolicy().hasHeightForWidth())
        self.campo1_1.setSizePolicy(sizePolicy1)
        self.campo1_1.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo1_1, 2, 0, 1, 1)

        self.campo1_2 = QPushButton(self.centralwidget)
        self.campo1_2.setObjectName(u"campo1_2")
        sizePolicy1.setHeightForWidth(self.campo1_2.sizePolicy().hasHeightForWidth())
        self.campo1_2.setSizePolicy(sizePolicy1)
        self.campo1_2.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo1_2, 2, 1, 1, 1)

        self.campo1_3 = QPushButton(self.centralwidget)
        self.campo1_3.setObjectName(u"campo1_3")
        sizePolicy1.setHeightForWidth(self.campo1_3.sizePolicy().hasHeightForWidth())
        self.campo1_3.setSizePolicy(sizePolicy1)
        self.campo1_3.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo1_3, 2, 2, 1, 1)

        self.campo2_1 = QPushButton(self.centralwidget)
        self.campo2_1.setObjectName(u"campo2_1")
        sizePolicy1.setHeightForWidth(self.campo2_1.sizePolicy().hasHeightForWidth())
        self.campo2_1.setSizePolicy(sizePolicy1)
        self.campo2_1.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo2_1, 3, 0, 1, 1)

        self.campo3_2 = QPushButton(self.centralwidget)
        self.campo3_2.setObjectName(u"campo3_2")
        sizePolicy1.setHeightForWidth(self.campo3_2.sizePolicy().hasHeightForWidth())
        self.campo3_2.setSizePolicy(sizePolicy1)
        self.campo3_2.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo3_2, 4, 1, 1, 1)

        self.campo3_3 = QPushButton(self.centralwidget)
        self.campo3_3.setObjectName(u"campo3_3")
        sizePolicy1.setHeightForWidth(self.campo3_3.sizePolicy().hasHeightForWidth())
        self.campo3_3.setSizePolicy(sizePolicy1)
        self.campo3_3.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo3_3, 4, 2, 1, 1)

        self.campo3_1 = QPushButton(self.centralwidget)
        self.campo3_1.setObjectName(u"campo3_1")
        sizePolicy1.setHeightForWidth(self.campo3_1.sizePolicy().hasHeightForWidth())
        self.campo3_1.setSizePolicy(sizePolicy1)
        self.campo3_1.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo3_1, 4, 0, 1, 1)

        self.campo2_3 = QPushButton(self.centralwidget)
        self.campo2_3.setObjectName(u"campo2_3")
        sizePolicy1.setHeightForWidth(self.campo2_3.sizePolicy().hasHeightForWidth())
        self.campo2_3.setSizePolicy(sizePolicy1)
        self.campo2_3.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo2_3, 3, 2, 1, 1)

        self.campo2_2 = QPushButton(self.centralwidget)
        self.campo2_2.setObjectName(u"campo2_2")
        sizePolicy1.setHeightForWidth(self.campo2_2.sizePolicy().hasHeightForWidth())
        self.campo2_2.setSizePolicy(sizePolicy1)
        self.campo2_2.setStyleSheet(u"background-color: qconicalgradient(cx:0, cy:0, angle:4.3, stop:0 rgba(255, 0, 0, 255), stop:0.339795 rgba(255, 0, 0, 255), stop:0.339799 rgba(255, 255, 255, 255), stop:0.662444 rgba(255, 255, 255, 255), stop:0.662469 rgba(0, 0, 255, 255), stop:1 rgba(0, 223, 255, 255));")

        self.gridLayout.addWidget(self.campo2_2, 3, 1, 1, 1)

        self.placar = QLabel(self.centralwidget)
        self.placar.setObjectName(u"placar")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.placar.sizePolicy().hasHeightForWidth())
        self.placar.setSizePolicy(sizePolicy2)
        self.placar.setStyleSheet(u"background-color: rgb(178, 182, 195);")

        self.gridLayout.addWidget(self.placar, 0, 1, 1, 2)

        Jogodavelha.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Jogodavelha)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 487, 21))
        Jogodavelha.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Jogodavelha)
        self.statusbar.setObjectName(u"statusbar")
        Jogodavelha.setStatusBar(self.statusbar)

        self.retranslateUi(Jogodavelha)

        QMetaObject.connectSlotsByName(Jogodavelha)
    # setupUi

    def retranslateUi(self, Jogodavelha):
        Jogodavelha.setWindowTitle(QCoreApplication.translate("Jogodavelha", u"MainWindow", None))
        self.reiniciar.setText(QCoreApplication.translate("Jogodavelha", u"Reiniciar", None))
        self.campo1_1.setText("")
        self.campo1_2.setText("")
        self.campo1_3.setText("")
        self.campo2_1.setText("")
        self.campo3_2.setText("")
        self.campo3_3.setText("")
        self.campo3_1.setText("")
        self.campo2_3.setText("")
        self.campo2_2.setText("")
        self.placar.setText(QCoreApplication.translate("Jogodavelha", u"Placar X: 0 O: 0", None))
    # retranslateUi

