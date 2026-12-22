# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDateEdit,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QSpacerItem, QTableView, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(960, 640)
        self.categoriesAction = QAction(MainWindow)
        self.categoriesAction.setObjectName(u"categoriesAction")
        self.tagsAction = QAction(MainWindow)
        self.tagsAction.setObjectName(u"tagsAction")
        self.budgetAction = QAction(MainWindow)
        self.budgetAction.setObjectName(u"budgetAction")
        self.reportAction = QAction(MainWindow)
        self.reportAction.setObjectName(u"reportAction")
        self.exportAction = QAction(MainWindow)
        self.exportAction.setObjectName(u"exportAction")
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.mainMenu = QMenu(self.menubar)
        self.mainMenu.setObjectName(u"mainMenu")
        self.algorithmMenu = QMenu(self.mainMenu)
        self.algorithmMenu.setObjectName(u"algorithmMenu")
        MainWindow.setMenuBar(self.menubar)
        self.centralWidget = QWidget(MainWindow)
        self.centralWidget.setObjectName(u"centralWidget")
        self.mainLayout = QVBoxLayout(self.centralWidget)
        self.mainLayout.setObjectName(u"mainLayout")
        self.pageTitle = QLabel(self.centralWidget)
        self.pageTitle.setObjectName(u"pageTitle")

        self.mainLayout.addWidget(self.pageTitle)

        self.filtersLayout = QHBoxLayout()
        self.filtersLayout.setObjectName(u"filtersLayout")
        self.dateFromCheck = QCheckBox(self.centralWidget)
        self.dateFromCheck.setObjectName(u"dateFromCheck")

        self.filtersLayout.addWidget(self.dateFromCheck)

        self.dateFromEdit = QDateEdit(self.centralWidget)
        self.dateFromEdit.setObjectName(u"dateFromEdit")
        self.dateFromEdit.setCalendarPopup(True)
        self.dateFromEdit.setEnabled(False)

        self.filtersLayout.addWidget(self.dateFromEdit)

        self.dateToCheck = QCheckBox(self.centralWidget)
        self.dateToCheck.setObjectName(u"dateToCheck")

        self.filtersLayout.addWidget(self.dateToCheck)

        self.dateToEdit = QDateEdit(self.centralWidget)
        self.dateToEdit.setObjectName(u"dateToEdit")
        self.dateToEdit.setCalendarPopup(True)
        self.dateToEdit.setEnabled(False)

        self.filtersLayout.addWidget(self.dateToEdit)

        self.amountMinEdit = QLineEdit(self.centralWidget)
        self.amountMinEdit.setObjectName(u"amountMinEdit")

        self.filtersLayout.addWidget(self.amountMinEdit)

        self.amountMaxEdit = QLineEdit(self.centralWidget)
        self.amountMaxEdit.setObjectName(u"amountMaxEdit")

        self.filtersLayout.addWidget(self.amountMaxEdit)

        self.categoryCombo = QComboBox(self.centralWidget)
        self.categoryCombo.setObjectName(u"categoryCombo")

        self.filtersLayout.addWidget(self.categoryCombo)

        self.tagCombo = QComboBox(self.centralWidget)
        self.tagCombo.setObjectName(u"tagCombo")

        self.filtersLayout.addWidget(self.tagCombo)


        self.mainLayout.addLayout(self.filtersLayout)

        self.searchLayout = QHBoxLayout()
        self.searchLayout.setObjectName(u"searchLayout")
        self.searchEdit = QLineEdit(self.centralWidget)
        self.searchEdit.setObjectName(u"searchEdit")
        self.searchEdit.setClearButtonEnabled(True)

        self.searchLayout.addWidget(self.searchEdit)

        self.resetButton = QPushButton(self.centralWidget)
        self.resetButton.setObjectName(u"resetButton")

        self.searchLayout.addWidget(self.resetButton)


        self.mainLayout.addLayout(self.searchLayout)

        self.transactionsView = QTableView(self.centralWidget)
        self.transactionsView.setObjectName(u"transactionsView")

        self.mainLayout.addWidget(self.transactionsView)

        self.buttonsLayout = QHBoxLayout()
        self.buttonsLayout.setObjectName(u"buttonsLayout")
        self.primaryButton = QPushButton(self.centralWidget)
        self.primaryButton.setObjectName(u"primaryButton")

        self.buttonsLayout.addWidget(self.primaryButton)

        self.editButton = QPushButton(self.centralWidget)
        self.editButton.setObjectName(u"editButton")

        self.buttonsLayout.addWidget(self.editButton)

        self.dangerButton = QPushButton(self.centralWidget)
        self.dangerButton.setObjectName(u"dangerButton")

        self.buttonsLayout.addWidget(self.dangerButton)

        self.buttonsLayout_spacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttonsLayout.addItem(self.buttonsLayout_spacer)

        self.balanceLabel = QLabel(self.centralWidget)
        self.balanceLabel.setObjectName(u"balanceLabel")

        self.buttonsLayout.addWidget(self.balanceLabel)


        self.mainLayout.addLayout(self.buttonsLayout)

        MainWindow.setCentralWidget(self.centralWidget)

        self.menubar.addAction(self.mainMenu.menuAction())
        self.mainMenu.addAction(self.categoriesAction)
        self.mainMenu.addAction(self.tagsAction)
        self.mainMenu.addAction(self.budgetAction)
        self.mainMenu.addAction(self.reportAction)
        self.mainMenu.addAction(self.exportAction)
        self.mainMenu.addAction(self.algorithmMenu.menuAction())

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Smart Budget", None))
        self.categoriesAction.setText(QCoreApplication.translate("MainWindow", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0456\u0457", None))
        self.tagsAction.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0456\u0442\u043a\u0438", None))
        self.budgetAction.setText(QCoreApplication.translate("MainWindow", u"\u0411\u044e\u0434\u0436\u0435\u0442", None))
        self.reportAction.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0456\u0430\u0433\u0440\u0430\u043c\u0430 \u0432\u0438\u0442\u0440\u0430\u0442", None))
        self.exportAction.setText(QCoreApplication.translate("MainWindow", u"\u0415\u043a\u0441\u043f\u043e\u0440\u0442 \u0443 CSV\u2026", None))
        self.mainMenu.setTitle(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u043d\u044e", None))
        self.algorithmMenu.setTitle(QCoreApplication.translate("MainWindow", u"\u0410\u043b\u0433\u043e\u0440\u0438\u0442\u043c \u043f\u0435\u0440\u0435\u0432\u0456\u0440\u043a\u0438", None))
        self.pageTitle.setText(QCoreApplication.translate("MainWindow", u"Smart Budget", None))
        self.dateFromCheck.setText(QCoreApplication.translate("MainWindow", u"\u0417", None))
        self.dateFromEdit.setDisplayFormat(QCoreApplication.translate("MainWindow", u"dd.MM.yyyy", None))
        self.dateToCheck.setText(QCoreApplication.translate("MainWindow", u"\u043f\u043e", None))
        self.dateToEdit.setDisplayFormat(QCoreApplication.translate("MainWindow", u"dd.MM.yyyy", None))
        self.amountMinEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0421\u0443\u043c\u0430 \u0432\u0456\u0434", None))
        self.amountMaxEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0421\u0443\u043c\u0430 \u0434\u043e", None))
        self.searchEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0448\u0443\u043a \u0432 \u043e\u043f\u0438\u0441\u0456", None))
        self.resetButton.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043a\u0438\u043d\u0443\u0442\u0438 \u0444\u0456\u043b\u044c\u0442\u0440\u0438", None))
        self.primaryButton.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0434\u0430\u0442\u0438", None))
        self.editButton.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0434\u0430\u0433\u0443\u0432\u0430\u0442\u0438", None))
        self.dangerButton.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0438\u0434\u0430\u043b\u0438\u0442\u0438", None))
    # retranslateUi

