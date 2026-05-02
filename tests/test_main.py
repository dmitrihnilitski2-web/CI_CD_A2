import pytest
from main import generate_data, clean_and_optimize


def test_generate_data_shape():
    """Тест: перевірка, чи створюється правильна кількість рядків та колонок."""
    df = generate_data(n=10)
    assert df.shape == (10, 3)
    assert list(df.columns) == ['city', 'product', 'sales']


def test_clean_and_optimize():
    """Тест: перевірка очистки пробілів, регістру та конвертації типів."""
    df = generate_data(n=10)
    df_clean = clean_and_optimize(df)

    assert df_clean['city'].dtype.name == 'category'
    assert df_clean['product'].dtype.name == 'category'

    for city in df_clean['city'].unique():
        assert city == city.strip().lower()