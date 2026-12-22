# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'budget_dialog.ui'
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
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_BudgetDialog(object):
    def setupUi(self, BudgetDialog):
        if not BudgetDialog.objectName():
            BudgetDialog.setObjectName(u"BudgetDialog")
        BudgetDialog.resize(620, 420)
        self.dialogLayout = QVBoxLayout(BudgetDialog)
        self.dialogLayout.setObjectName(u"dialogLayout")
        self.monthLayout = QHBoxLayout()
        self.monthLayout.setObjectName(u"monthLayout")
        self.monthLabel = QLabel(BudgetDialog)
        self.monthLabel.setObjectName(u"monthLabel")

        self.monthLayout.addWidget(self.monthLabel)

        self.monthEdit = QDateEdit(BudgetDialog)
        self.monthEdit.setObjectName(u"monthEdit")

        self.monthLayout.addWidget(self.monthEdit)

        self.monthLayout_spacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.monthLayout.addItem(self.monthLayout_spacer)


        self.dialogLayout.addLayout(self.monthLayout)

        self.budgetTable = QTableWidget(BudgetDialog)
        self.budgetTable.setObjectName(u"budgetTable")

        self.dialogLayout.addWidget(self.budgetTable)

        self.limitLayout = QHBoxLayout()
        self.limitLayout.setObjectName(u"limitLayout")
        self.limitLabel = QLabel(BudgetDialog)
        self.limitLabel.setObjectName(u"limitLabel")

        self.limitLayout.addWidget(self.limitLabel)

        self.limitEdit = QLineEdit(BudgetDialog)
        self.limitEdit.setObjectName(u"limitEdit")

        self.limitLayout.addWidget(self.limitEdit)

        self.primaryButton = QPushButton(BudgetDialog)
        self.primaryButton.setObjectName(u"primaryButton")
        self.primaryButton.setAutoDefault(False)
        self.primaryButton.setEnabled(False)

        self.limitLayout.addWidget(self.primaryButton)

        self.dangerButton = QPushButton(BudgetDialog)
        self.dangerButton.setObjectName(u"dangerButton")
        self.dangerButton.setAutoDefault(False)
        self.dangerButton.setEnabled(False)

        self.limitLayout.addWidget(self.dangerButton)


        self.dialogLayout.addLayout(self.limitLayout)


        self.retranslateUi(BudgetDialog)

        QMetaObject.connectSlotsByName(BudgetDialog)
    # setupUi

    def retranslateUi(self, BudgetDialog):
        BudgetDialog.setWindowTitle(QCoreApplication.translate("BudgetDialog", u"\u0411\u044e\u0434\u0436\u0435\u0442", None))
        self.monthLabel.setText(QCoreApplication.translate("BudgetDialog", u"\u041c\u0456\u0441\u044f\u0446\u044c:", None))
        self.monthEdit.setDisplayFormat(QCoreApplication.translate("BudgetDialog", u"MM.yyyy", None))
        self.limitLabel.setText(QCoreApplication.translate("BudgetDialog", u"\u041b\u0456\u043c\u0456\u0442, \u0433\u0440\u043d:", None))
        self.limitEdit.setPlaceholderText(QCoreApplication.translate("BudgetDialog", u"0,00", None))
        self.primaryButton.setText(QCoreApplication.translate("BudgetDialog", u"\u0412\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u0438", None))
        self.dangerButton.setText(QCoreApplication.translate("BudgetDialog", u"\u041f\u0440\u0438\u0431\u0440\u0430\u0442\u0438", None))
    # retranslateUi

