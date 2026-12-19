"""Сохранение результатов в JSON."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any


class StorageError(Exception):
    """Не удалось прочитать или записать результаты."""


class ResultStorage:
    """Файл с результатами игровых сессий."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def load(self) -> list[dict[str, Any]]:
        """Прочитать все результаты.

        Returns:
            Список результатов; пустой, если файла ещё нет.

        Raises:
            StorageError: Если файл повреждён или недоступен.
        """
        if not self.path.exists():
            return []
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise StorageError(f"Ошибка чтения {self.path}") from error
        if not isinstance(data, list):
            raise StorageError("В файле должен быть список")
        return data

    def save(self, result: dict[str, Any]) -> None:
        """Добавить результат, дописав дату и время.

        Raises:
            StorageError: Если запись не удалась. Повреждённый файл
                не перезаписывается.
        """
        results = self.load()
        stamp = datetime.now().isoformat(timespec="seconds")
        results.append({"date": stamp, **result})
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(
                json.dumps(results, ensure_ascii=False, indent=2),
                encoding="utf-8")
        except OSError as error:
            raise StorageError(f"Ошибка записи {self.path}") from error

    def best_score(self) -> int:
        """Лучший счёт за всё время."""
        return max((item.get("score", 0) for item in self.load()), default=0)
