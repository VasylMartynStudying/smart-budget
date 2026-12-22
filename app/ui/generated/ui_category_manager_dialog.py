# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'category_manager_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTabWidget, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_CategoryManagerDialog(object):
    def setupUi(self, CategoryManagerDialog):
        if not CategoryManagerDialog.objectName():
            CategoryManagerDialog.setObjectName(u"CategoryManagerDialog")
        CategoryManagerDialog.resize(480, 420)
        self.dialogLayout = QVBoxLayout(CategoryManagerDialog)
        self.dialogLayout.setObjectName(u"dialogLayout")
        self.tabs = QTabWidget(CategoryManagerDialog)
        self.tabs.setObjectName(u"tabs")
        self.incomeTable = QTableWidget()
        self.incomeTable.setObjectName(u"incomeTable")
        self.tabs.addTab(self.incomeTable, "")
        self.expenseTable = QTableWidget()
        self.expenseTable.setObjectName(u"expenseTable")
        self.tabs.addTab(self.expenseTable, "")

        self.dialogLayout.addWidget(self.tabs)

        self.nameLayout = QHBoxLayout()
        self.nameLayout.setObjectName(u"nameLayout")
        self.nameLabel = QLabel(CategoryManagerDialog)
        self.nameLabel.setObjectName(u"nameLabel")

        self.nameLayout.addWidget(self.nameLabel)

        self.nameEdit = QLineEdit(CategoryManagerDialog)
        self.nameEdit.setObjectName(u"nameEdit")

        self.nameLayout.addWidget(self.nameEdit)


        self.dialogLayout.addLayout(self.nameLayout)

        self.buttonsLayout = QHBoxLayout()
        self.buttonsLayout.setObjectName(u"buttonsLayout")
        self.primaryButton = QPushButton(CategoryManagerDialog)
        self.primaryButton.setObjectName(u"primaryButton")
        self.primaryButton.setAutoDefault(False)

        self.buttonsLayout.addWidget(self.primaryButton)

        self.editButton = QPushButton(CategoryManagerDialog)
        self.editButton.setObjectName(u"editButton")
        self.editButton.setAutoDefault(False)
        self.editButton.setEnabled(False)

        self.buttonsLayout.addWidget(self.editButton)

        self.dangerButton = QPushButton(CategoryManagerDialog)
        self.dangerButton.setObjectName(u"dangerButton")
        self.dangerButton.setAutoDefault(False)
        self.dangerButton.setEnabled(False)

        self.buttonsLayout.addWidget(self.dangerButton)


        self.dialogLayout.addLayout(self.buttonsLayout)


        self.retranslateUi(CategoryManagerDialog)

        self.tabs.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(CategoryManagerDialog)
    # setupUi

    def retranslateUi(self, CategoryManagerDialog):
        CategoryManagerDialog.setWindowTitle(QCoreApplication.translate("CategoryManagerDialog", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0456\u0457", None))
        self.tabs.setTabText(self.tabs.indexOf(self.incomeTable), QCoreApplication.translate("CategoryManagerDialog", u"\u0414\u043e\u0445\u043e\u0434\u0438", None))
        self.tabs.setTabText(self.tabs.indexOf(self.expenseTable), QCoreApplication.translate("CategoryManagerDialog", u"\u0412\u0438\u0442\u0440\u0430\u0442\u0438", None))
        self.nameLabel.setText(QCoreApplication.translate("CategoryManagerDialog", u"\u041d\u0430\u0437\u0432\u0430:", None))
        self.nameEdit.setPlaceholderText(QCoreApplication.translate("CategoryManagerDialog", u"\u041d\u0430\u0437\u0432\u0430 \u043a\u0430\u0442\u0435\u0433\u043e\u0440\u0456\u0457", None))
        self.primaryButton.setText(QCoreApplication.translate("CategoryManagerDialog", u"\u0414\u043e\u0434\u0430\u0442\u0438", None))
        self.editButton.setText(QCoreApplication.translate("CategoryManagerDialog", u"\u0420\u0435\u0434\u0430\u0433\u0443\u0432\u0430\u0442\u0438", None))
        self.dangerButton.setText(QCoreApplication.translate("CategoryManagerDialog", u"\u0412\u0438\u0434\u0430\u043b\u0438\u0442\u0438", None))
    # retranslateUi

