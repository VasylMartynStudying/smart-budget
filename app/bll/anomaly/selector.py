from app.bll.anomaly.detector import AnomalyDetector
from app.bll.anomaly.strategies import IQRStrategy, ZScoreStrategy
from app.dal.settings_repository import SettingsRepository

STRATEGIES = {
    "zscore": ("Z-score (середнє та відхилення)", ZScoreStrategy),
    "iqr": ("IQR (міжквартильний розмах)", IQRStrategy),
}
DEFAULT_STRATEGY = "zscore"
SETTING_KEY = "anomaly_strategy"


class StrategySelector:
    """Перемикає алгоритм детектора та запам'ятовує вибір."""

    def __init__(self, detector: AnomalyDetector, settings: SettingsRepository) -> None:
        self._detector = detector
        self._settings = settings
        saved = settings.get(SETTING_KEY)
        self._current = saved if saved in STRATEGIES else DEFAULT_STRATEGY
        self._apply()

    @property
    def current(self) -> str:
        return self._current

    def select(self, key: str) -> None:
        if key not in STRATEGIES:
            raise ValueError(f"Unknown strategy: {key}")
        self._settings.set(SETTING_KEY, key)
        self._current = key
        self._apply()

    def _apply(self) -> None:
        self._detector.set_strategy(STRATEGIES[self._current][1]())
