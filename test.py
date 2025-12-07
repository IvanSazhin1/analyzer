import analyzer as pa


def test_read_valid():
    purchases = pa.read_purchases("purchases.txt")
    assert len(purchases) > 0


def test_skip_invalid_lines():
    errors = pa.count_errors("purchases.txt")
    assert errors > 0


def test_total_spent():
    purchases = pa.read_purchases("purchases.txt")
    total = pa.total_spent(purchases)
    assert total > 0


def test_spent_by_category():
    purchases = pa.read_purchases("purchases.txt")
    cats = pa.spent_by_category(purchases)
    assert "food" in cats
    assert cats["food"] > 0


def test_top_n():
    purchases = pa.read_purchases("purchases.txt")
    top = pa.top_n_expensive(purchases, 3)
    assert len(top) == 3
    assert top[0]["price"] * top[0]["qty"] >= top[1]["price"] * top[1]["qty"]


def test_invalid_data_examples():
    """Проверяем, что строки с ошибками действительно не проходят."""
    bad_samples = [
        ";;;;\n",
        "2025-01-01;food;Milk;abc;2\n",
        "2025-01-01;food;Milk;-1;2\n",
        " \n",
    ]
    for line in bad_samples:
        assert pa._parse_line(line) is None