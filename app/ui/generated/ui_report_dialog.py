# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'report_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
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
from PySide6.QtWidgets import (QApplication, QDateEdit, QDialog, QHBoxLayout,
    QLabel, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_ReportDialog(object):
    def setupUi(self, ReportDialog):
        if not ReportDialog.objectName():
            ReportDialog.setObjectName(u"ReportDialog")
        ReportDialog.resize(760, 520)
        self.dialogLayout = QVBoxLayout(ReportDialog)
        self.dialogLayout.setObjectName(u"dialogLayout")
        self.periodLayout = QHBoxLayout()
        self.periodLayout.setObjectName(u"periodLayout")
        self.fromLabel = QLabel(ReportDialog)
        self.fromLabel.setObjectName(u"fromLabel")

        self.periodLayout.addWidget(self.fromLabel)

        self.dateFromEdit = QDateEdit(ReportDialog)
        self.dateFromEdit.setObjectName(u"dateFromEdit")
        self.dateFromEdit.setCalendarPopup(True)

        self.periodLayout.addWidget(self.dateFromEdit)

        self.toLabel = QLabel(ReportDialog)
        self.toLabel.setObjectName(u"toLabel")

        self.periodLayout.addWidget(self.toLabel)

        self.dateToEdit = QDateEdit(ReportDialog)
        self.dateToEdit.setObjectName(u"dateToEdit")
        self.dateToEdit.setCalendarPopup(True)

        self.periodLayout.addWidget(self.dateToEdit)

        self.periodLayout_spacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.periodLayout.addItem(self.periodLayout_spacer)

        self.totalLabel = QLabel(ReportDialog)
        self.totalLabel.setObjectName(u"totalLabel")

        self.periodLayout.addWidget(self.totalLabel)


        self.dialogLayout.addLayout(self.periodLayout)

        self.chartLayout = QVBoxLayout()
        self.chartLayout.setObjectName(u"chartLayout")

        self.dialogLayout.addLayout(self.chartLayout)


        self.retranslateUi(ReportDialog)

        QMetaObject.connectSlotsByName(ReportDialog)
    # setupUi

    def retranslateUi(self, ReportDialog):
        ReportDialog.setWindowTitle(QCoreApplication.translate("ReportDialog", u"\u0421\u0442\u0440\u0443\u043a\u0442\u0443\u0440\u0430 \u0432\u0438\u0442\u0440\u0430\u0442", None))
        self.fromLabel.setText(QCoreApplication.translate("ReportDialog", u"\u0417", None))
        self.dateFromEdit.setDisplayFormat(QCoreApplication.translate("ReportDialog", u"dd.MM.yyyy", None))
        self.toLabel.setText(QCoreApplication.translate("ReportDialog", u"\u043f\u043e", None))
        self.dateToEdit.setDisplayFormat(QCoreApplication.translate("ReportDialog", u"dd.MM.yyyy", None))
    # retranslateUi

