""""
Модуль с утилитами для работы с транзакциями.
"""

from pathlib import Path
from typing import Any, Dict, List

import pandas as pd


def load_transactions_from_excel(file_path: str) -> List[Dict[str, Any]]:
    """
    Загружает транзакции из Excel-файла.

    Args:
        file_path: Путь до Excel-файла.

    Returns:
        Список словарей с данными о транзакциях.
        При ошибке возвращает пустой список.
    """
    path = Path(file_path)

    if not path.exists():
        return []

    if not path.is_file():
        return []

    try:
        df = pd.read_excel(file_path, dtype=str)
        df = df.where(pd.notnull(df), None)
        return df.to_dict(orient='records')

    except Exception:
        return []
