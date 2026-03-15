"""
item.py
En "dum" klass, innehåller bara konstruktorn, ingen logik.
Behöver inte testas enligt uppgiften.
"""


class Item:
    def __init__(self, name: str, rent_price: float, amount: int):
        self.name = name
        self.rent_price = rent_price
        self.amount = amount
