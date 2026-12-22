import math
from dataclasses import dataclass


@dataclass
class RunningStats:
    """Інкрементальні середнє та дисперсія за алгоритмом Велфорда, O(1)."""

    count: int = 0
    mean: float = 0.0
    m2: float = 0.0

    def add(self, value: float) -> None:
        self.count += 1
        delta = value - self.mean
        self.mean += delta / self.count
        self.m2 += delta * (value - self.mean)

    def remove(self, value: float) -> None:
        """Зворотний крок: прибирає раніше додане значення."""
        if self.count <= 1:
            self.count, self.mean, self.m2 = 0, 0.0, 0.0
            return
        previous_mean = (self.count * self.mean - value) / (self.count - 1)
        self.m2 -= (value - previous_mean) * (value - self.mean)
        self.m2 = max(self.m2, 0.0)
        self.mean = previous_mean
        self.count -= 1

    @property
    def std(self) -> float:
        """Вибіркове стандартне відхилення."""
        if self.count < 2:
            return 0.0
        return math.sqrt(self.m2 / (self.count - 1))
