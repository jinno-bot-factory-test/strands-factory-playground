from playground.pricing import Item, apply_discount, subtotal, with_tax


def test_subtotal():
    items = [Item("りんご", 150, 2), Item("みかん", 80, 3)]
    assert subtotal(items) == 540


def test_apply_discount_zero():
    assert apply_discount(1000, 0) == 1000


def test_with_tax():
    assert with_tax(1000) == 1100


def test_apply_discount():
    assert apply_discount(2000, 0) == 2000
