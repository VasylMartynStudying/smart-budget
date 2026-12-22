from PySide6.QtCharts import QChart, QChartView, QPieSeries
from PySide6.QtCore import QDate, Qt
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QDialog, QWidget

from app.bll.exceptions import ValidationError
from app.bll.money import format_amount
from app.bll.report_service import ReportService
from app.models.transaction import TransactionFilter
from app.ui.generated.ui_report_dialog import Ui_ReportDialog

MAX_SLICES = 8


class ReportDialog(QDialog):
    def __init__(self, service: ReportService, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._service = service
        self.ui = Ui_ReportDialog()
        self.ui.setupUi(self)

        self.chart = QChart()
        self.chart.legend().setAlignment(Qt.AlignmentFlag.AlignRight)
        view = QChartView(self.chart)
        view.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.ui.chartLayout.addWidget(view)

        today = QDate.currentDate()
        self.ui.dateFromEdit.setDate(QDate(today.year(), today.month(), 1))
        self.ui.dateToEdit.setDate(today)
        self.ui.dateFromEdit.dateChanged.connect(self._reload)
        self.ui.dateToEdit.dateChanged.connect(self._reload)
        self._reload()

    def _reload(self) -> None:
        criteria = TransactionFilter(
            date_from=self.ui.dateFromEdit.date().toPython(),
            date_to=self.ui.dateToEdit.date().toPython(),
        )
        self.chart.removeAllSeries()
        try:
            data = self._service.expense_structure(criteria)
        except ValidationError as exc:
            self.ui.totalLabel.clear()
            self.chart.setTitle(str(exc))
            return
        total = sum(amount for _, amount in data)
        self.ui.totalLabel.setText(f"Усього: {format_amount(total)} грн")
        self.chart.setTitle("" if data else "За цей період витрат немає")
        if not data:
            return

        if len(data) > MAX_SLICES:  # дрібні категорії об'єднуємо
            rest = sum(amount for _, amount in data[MAX_SLICES - 1 :])
            data = [*data[: MAX_SLICES - 1], ("Інше", rest)]
        series = QPieSeries()
        for name, amount in data:
            share = amount * 100 / total
            series.append(f"{name}: {format_amount(amount)} ({share:.1f}%)", amount)
        self.chart.addSeries(series)
