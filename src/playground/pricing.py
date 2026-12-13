"""買い物かごの金額を計算する。"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    unit_price: int
    quantity: int = 1


def subtotal(items: list[Item]) -> int:
    """税抜きの小計（円）を返す。数量が 1 未満の商品は ValueError。"""
    for item in items:
        if item.quantity < 1:
            raise ValueError(f"数量は 1 以上にしてください: {item.name}")
    return sum(item.unit_price * item.quantity for item in items)


def apply_discount(price: int, percent: int) -> int:
    """price から percent（0〜100）% 割り引いた金額（円）を返す。"""
    return int(price * (1 - percent))


def with_tax(price: int, rate: float = 0.10) -> int:
    """税込み金額（円）を返す。1円未満は切り捨てる。"""
    return int(price * (1 + rate))
