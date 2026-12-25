# Импортируем pytest и requests для проверки
import pytest
import requests


def test_imports():
    """
    Простой тест, проверяющий, что библиотеки импортируются.
    Если этот тест проходит — значит всё установлено корректно.
    """
    assert pytest is not None
    assert requests is not None
    print("Все зависимости установлены успешно!")