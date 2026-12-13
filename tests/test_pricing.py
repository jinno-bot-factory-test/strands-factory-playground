import pytest

from playground.pricing import Item, apply_discount, subtotal, with_tax


def test_subtotal():
    items = [Item("りんご", 150, 2), Item("みかん", 80, 3)]
    assert subtotal(items) == 540


@pytest.mark.parametrize("quantity", [0, -1])
def test_subtotal_rejects_quantity_below_one(quantity):
    with pytest.raises(ValueError, match="数量は 1 以上"):
        subtotal([Item("みかん", 80, quantity)])


def test_apply_discount_zero():
    assert apply_discount(1000, 0) == 1000


def test_with_tax():
    assert with_tax(1000) == 1100
