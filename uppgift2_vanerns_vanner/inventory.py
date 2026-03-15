"""
inventory.py
Representerar klubbens inventarier som kan hyras ut till medlemmar.
"""

from item import Item


class Inventory:
    def __init__(self):
        # Nyckel = item-namn, värde = Item-objekt
        self._items: dict[str, Item] = {}

    def set_item(self, name: str, rent_price: float, amount: int):
        """
        Lägger till eller uppdaterar ett föremål i lagret.

        Parametrar:
            name (str)          : Föremålets namn
            rent_price (float)  : Hyrespris
            amount (int)        : Antal exemplar
        """
        self._items[name] = Item(name, rent_price, amount)

    def rent(self, item_name: str) -> bool:
        """
        Hyr ut ett exemplar av föremålet.

        Parametrar:
            item_name (str): Namn på föremålet som ska hyras

        Returvärde:
            True om uthyrning lyckades, False om föremålet
            inte finns eller är sluthyrt
        """
        item = self._items.get(item_name)
        if item is None or item.amount <= 0:
            return False
        item.amount -= 1
        return True

    def get_amount_left(self, name: str) -> int:
        """
        Returnerar antal kvarvarande exemplar av ett föremål.

        Parametrar:
            name (str): Föremålets namn

        Returvärde:
            Antal exemplar kvar (int). Returnerar 0 om föremålet inte finns.
        """
        item = self._items.get(name)
        if item is None:
            return 0
        return item.amount
