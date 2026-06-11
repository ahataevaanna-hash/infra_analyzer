from typing import Dict, Any

class RuntimeConfigService:
    """Сервис для хранения и обновления динамических параметров."""
    def __init__(self):
        self._config = {
            "log_level": "INFO",
            "feature_flag": True,
            "maintenance_mode": False,
            "runtime_message": "Система работает в обычном режиме"
        }

    def get_all(self) -> Dict[str, Any]:
        return self._config.copy()

    def update(self, new_values: Dict[str, Any]) -> Dict[str, Any]:
        for key, value in new_values.items():
            if key in self._config:
                self._config[key] = value
        return self.get_all()