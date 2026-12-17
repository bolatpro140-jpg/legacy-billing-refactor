import pytest

from billing_service.storage import JsonOrderRepository


def test_missing_file_returns_empty_list(tmp_path):
    repository = JsonOrderRepository(tmp_path / "orders.json")

    assert repository.list_all() == []


def test_invalid_json_raises_error(tmp_path):
    file_path = tmp_path / "orders.json"
    file_path.write_text("{invalid json}", encoding="utf-8")
    repository = JsonOrderRepository(file_path)

    with pytest.raises(ValueError, match="некорректный JSON"):
        repository.list_all()


def test_json_object_instead_of_list_raises_error(tmp_path):
    file_path = tmp_path / "orders.json"
    file_path.write_text('{"order": 1}', encoding="utf-8")
    repository = JsonOrderRepository(file_path)

    with pytest.raises(ValueError, match="должен быть списком"):
        repository.list_all()


def test_invalid_order_record_raises_error(tmp_path):
    file_path = tmp_path / "orders.json"
    file_path.write_text("[1, 2, 3]", encoding="utf-8")
    repository = JsonOrderRepository(file_path)

    with pytest.raises(ValueError, match="некорректные записи"):
        repository.list_all()
