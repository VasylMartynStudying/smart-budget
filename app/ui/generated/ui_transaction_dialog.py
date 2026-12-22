# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'transaction_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QDialog,
    QFormLayout, QHBoxLayout, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_TransactionDialog(object):
    def setupUi(self, TransactionDialog):
        if not TransactionDialog.objectName():
            TransactionDialog.setObjectName(u"TransactionDialog")
        TransactionDialog.resize(420, 360)
        self.dialogLayout = QVBoxLayout(TransactionDialog)
        self.dialogLayout.setObjectName(u"dialogLayout")
        self.fields = QFormLayout()
        self.fields.setObjectName(u"fields")
        self.fields_label0 = QLabel(TransactionDialog)
        self.fields_label0.setObjectName(u"fields_label0")

        self.fields.setWidget(0, QFormLayout.ItemRole.LabelRole, self.fields_label0)

        self.typeCombo = QComboBox(TransactionDialog)
        self.typeCombo.setObjectName(u"typeCombo")

        self.fields.setWidget(0, QFormLayout.ItemRole.FieldRole, self.typeCombo)

        self.fields_label1 = QLabel(TransactionDialog)
        self.fields_label1.setObjectName(u"fields_label1")

        self.fields.setWidget(1, QFormLayout.ItemRole.LabelRole, self.fields_label1)

        self.categoryCombo = QComboBox(TransactionDialog)
        self.categoryCombo.setObjectName(u"categoryCombo")

        self.fields.setWidget(1, QFormLayout.ItemRole.FieldRole, self.categoryCombo)

        self.fields_label2 = QLabel(TransactionDialog)
        self.fields_label2.setObjectName(u"fields_label2")

        self.fields.setWidget(2, QFormLayout.ItemRole.LabelRole, self.fields_label2)

        self.amountEdit = QLineEdit(TransactionDialog)
        self.amountEdit.setObjectName(u"amountEdit")

        self.fields.setWidget(2, QFormLayout.ItemRole.FieldRole, self.amountEdit)

        self.fields_label3 = QLabel(TransactionDialog)
        self.fields_label3.setObjectName(u"fields_label3")

        self.fields.setWidget(3, QFormLayout.ItemRole.LabelRole, self.fields_label3)

        self.dateEdit = QDateEdit(TransactionDialog)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setCalendarPopup(True)

        self.fields.setWidget(3, QFormLayout.ItemRole.FieldRole, self.dateEdit)

        self.fields_label4 = QLabel(TransactionDialog)
        self.fields_label4.setObjectName(u"fields_label4")

        self.fields.setWidget(4, QFormLayout.ItemRole.LabelRole, self.fields_label4)

        self.descriptionEdit = QLineEdit(TransactionDialog)
        self.descriptionEdit.setObjectName(u"descriptionEdit")
        self.descriptionEdit.setMaxLength(500)

        self.fields.setWidget(4, QFormLayout.ItemRole.FieldRole, self.descriptionEdit)

        self.fields_label5 = QLabel(TransactionDialog)
        self.fields_label5.setObjectName(u"fields_label5")

        self.fields.setWidget(5, QFormLayout.ItemRole.LabelRole, self.fields_label5)

        self.tagList = QListWidget(TransactionDialog)
        self.tagList.setObjectName(u"tagList")

        self.fields.setWidget(5, QFormLayout.ItemRole.FieldRole, self.tagList)


        self.dialogLayout.addLayout(self.fields)

        self.dialogButtons = QHBoxLayout()
        self.dialogButtons.setObjectName(u"dialogButtons")
        self.dialogButtons_spacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.dialogButtons.addItem(self.dialogButtons_spacer)

        self.primaryButton = QPushButton(TransactionDialog)
        self.primaryButton.setObjectName(u"primaryButton")

        self.dialogButtons.addWidget(self.primaryButton)

        self.cancelButton = QPushButton(TransactionDialog)
        self.cancelButton.setObjectName(u"cancelButton")
        self.cancelButton.setAutoDefault(False)

        self.dialogButtons.addWidget(self.cancelButton)


        self.dialogLayout.addLayout(self.dialogButtons)


        self.retranslateUi(TransactionDialog)

        self.primaryButton.setDefault(True)


        QMetaObject.connectSlotsByName(TransactionDialog)
    # setupUi

    def retranslateUi(self, TransactionDialog):
        TransactionDialog.setWindowTitle(QCoreApplication.translate("TransactionDialog", u"\u041e\u043f\u0435\u0440\u0430\u0446\u0456\u044f", None))
        self.fields_label0.setText(QCoreApplication.translate("TransactionDialog", u"\u0422\u0438\u043f:", None))
        self.fields_label1.setText(QCoreApplication.translate("TransactionDialog", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0456\u044f:", None))
        self.fields_label2.setText(QCoreApplication.translate("TransactionDialog", u"\u0421\u0443\u043c\u0430, \u0433\u0440\u043d:", None))
        self.amountEdit.setPlaceholderText(QCoreApplication.translate("TransactionDialog", u"0,00", None))
        self.fields_label3.setText(QCoreApplication.translate("TransactionDialog", u"\u0414\u0430\u0442\u0430:", None))
        self.dateEdit.setDisplayFormat(QCoreApplication.translate("TransactionDialog", u"dd.MM.yyyy", None))
        self.fields_label4.setText(QCoreApplication.translate("TransactionDialog", u"\u041e\u043f\u0438\u0441:", None))
        self.fields_label5.setText(QCoreApplication.translate("TransactionDialog", u"\u041c\u0456\u0442\u043a\u0438:", None))
        self.primaryButton.setText(QCoreApplication.translate("TransactionDialog", u"\u0417\u0431\u0435\u0440\u0435\u0433\u0442\u0438", None))
        self.cancelButton.setText(QCoreApplication.translate("TransactionDialog", u"\u0421\u043a\u0430\u0441\u0443\u0432\u0430\u0442\u0438", None))
    # retranslateUi

