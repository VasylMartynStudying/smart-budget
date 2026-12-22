import statistics
from abc import ABC, abstractmethod
from collections.abc import Collection
from dataclasses import dataclass

from app.bll.anomaly.stats import RunningStats


@dataclass(frozen=True)
class Anomaly:
    typical: float  # звичайна сума у копійках
    is_higher: bool


class IAnomalyStrategy(ABC):
    @abstractmethod
    def check(
        self, amount: int, stats: RunningStats, values: Collection[int]
    ) -> Anomaly | None:
        """Порівнює суму з історією; None, якщо відхилення немає."""


class ZScoreStrategy(IAnomalyStrategy):
    def __init__(self, threshold: float = 2.0) -> None:
        self._threshold = threshold

    @staticmethod
    def score(amount: float, mean: float, std: float) -> float:
        return (amount - mean) / std

    def check(
        self, amount: int, stats: RunningStats, values: Collection[int]
    ) -> Anomaly | None:
        # Відхилення менше копійки означає, що всі суми однакові
        if stats.std < 1:
            return None
        z = self.score(amount, stats.mean, stats.std)
        if abs(z) <= self._threshold:
            return None
        return Anomaly(typical=stats.mean, is_higher=z > 0)


class IQRStrategy(IAnomalyStrategy):
    def __init__(self, factor: float = 1.5) -> None:
        self._factor = factor

    def check(
        self, amount: int, stats: RunningStats, values: Collection[int]
    ) -> Anomaly | None:
        if len(values) < 2:
            return None
        q1, median, q3 = statistics.quantiles(values, n=4, method="inclusive")
        spread = (q3 - q1) * self._factor
        if spread == 0 or q1 - spread <= amount <= q3 + spread:
            return None
        return Anomaly(typical=median, is_higher=amount > q3)
