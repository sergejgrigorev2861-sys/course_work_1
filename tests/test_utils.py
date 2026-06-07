from src.utils import load_transactions_from_excel


def test_load_transactions_from_excel_success(tmp_path):
    """Успешная загрузка Excel."""
    import pandas as pd
    test_data = pd.DataFrame({"id": [1, 2], "amount": [100, 200]})
    file_path = tmp_path / "test.xlsx"
    test_data.to_excel(file_path, index=False)

    result = load_transactions_from_excel(str(file_path))
    assert len(result) == 2


def test_load_transactions_from_excel_file_not_found():
    """Файл не найден."""
    result = load_transactions_from_excel("nonexistent.xlsx")
    assert result == []


def test_load_transactions_from_excel_not_a_file(tmp_path):
    """Путь ведёт к папке, а не к файлу."""
    result = load_transactions_from_excel(str(tmp_path))
    assert result == []


def test_load_transactions_from_excel_exception(tmp_path):
    """Ошибка при чтении Excel (битый файл)."""
    file_path = tmp_path / "bad.xlsx"
    file_path.write_text("not an excel file")

    result = load_transactions_from_excel(str(file_path))
    assert result == []
