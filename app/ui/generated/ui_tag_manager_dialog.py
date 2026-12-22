# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tag_manager_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLineEdit,
    QListWidget, QListWidgetItem, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_TagManagerDialog(object):
    def setupUi(self, TagManagerDialog):
        if not TagManagerDialog.objectName():
            TagManagerDialog.setObjectName(u"TagManagerDialog")
        TagManagerDialog.resize(380, 360)
        self.dialogLayout = QVBoxLayout(TagManagerDialog)
        self.dialogLayout.setObjectName(u"dialogLayout")
        self.tagList = QListWidget(TagManagerDialog)
        self.tagList.setObjectName(u"tagList")

        self.dialogLayout.addWidget(self.tagList)

        self.nameEdit = QLineEdit(TagManagerDialog)
        self.nameEdit.setObjectName(u"nameEdit")

        self.dialogLayout.addWidget(self.nameEdit)

        self.buttonsLayout = QHBoxLayout()
        self.buttonsLayout.setObjectName(u"buttonsLayout")
        self.primaryButton = QPushButton(TagManagerDialog)
        self.primaryButton.setObjectName(u"primaryButton")
        self.primaryButton.setAutoDefault(False)

        self.buttonsLayout.addWidget(self.primaryButton)

        self.editButton = QPushButton(TagManagerDialog)
        self.editButton.setObjectName(u"editButton")
        self.editButton.setAutoDefault(False)
        self.editButton.setEnabled(False)

        self.buttonsLayout.addWidget(self.editButton)

        self.dangerButton = QPushButton(TagManagerDialog)
        self.dangerButton.setObjectName(u"dangerButton")
        self.dangerButton.setAutoDefault(False)
        self.dangerButton.setEnabled(False)

        self.buttonsLayout.addWidget(self.dangerButton)


        self.dialogLayout.addLayout(self.buttonsLayout)


        self.retranslateUi(TagManagerDialog)

        QMetaObject.connectSlotsByName(TagManagerDialog)
    # setupUi

    def retranslateUi(self, TagManagerDialog):
        TagManagerDialog.setWindowTitle(QCoreApplication.translate("TagManagerDialog", u"\u041c\u0456\u0442\u043a\u0438", None))
        self.nameEdit.setPlaceholderText(QCoreApplication.translate("TagManagerDialog", u"\u041d\u0430\u0437\u0432\u0430 \u043c\u0456\u0442\u043a\u0438", None))
        self.primaryButton.setText(QCoreApplication.translate("TagManagerDialog", u"\u0414\u043e\u0434\u0430\u0442\u0438", None))
        self.editButton.setText(QCoreApplication.translate("TagManagerDialog", u"\u041f\u0435\u0440\u0435\u0439\u043c\u0435\u043d\u0443\u0432\u0430\u0442\u0438", None))
        self.dangerButton.setText(QCoreApplication.translate("TagManagerDialog", u"\u0412\u0438\u0434\u0430\u043b\u0438\u0442\u0438", None))
    # retranslateUi

