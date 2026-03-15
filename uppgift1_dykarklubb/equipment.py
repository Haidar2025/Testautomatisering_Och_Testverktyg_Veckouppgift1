"""
equipment.py
Representerar klubbens utrustning (t.ex. våtdräkter och syrgastuber).
Håller koll på hur många exemplar som finns och hur många som är uthyrda.
"""


class Equipment:
    """
    Ett enskilt utrustningsföremål i klubbens sortiment.

    Egenskaper:
        name (str)        : Namn, t.ex. 'Våtdräkt M'
        category (str)    : Typ av utrustning, t.ex. 'Våtdräkt' / 'Syrgastub'
        total (int)       : Totalt antal exemplar klubben äger
        available (int)   : Antal exemplar som för tillfället inte är uthyrda
    """

    def __init__(self, name: str, category: str, total: int):
        if total < 0:
            raise ValueError("Antal exemplar kan inte vara negativt.")
        self.name = name
        self.category = category
        self.total = total
        self.available = total

    def rent_out(self) -> bool:
        """
        Registrerar att ett exemplar hyrs ut.

        Returvärde:
            True om det finns exemplar kvar att hyra, annars False.
        """
        if self.available > 0:
            self.available -= 1
            return True
        return False

    def return_item(self) -> bool:
        """
        Registrerar att ett exemplar lämnas tillbaka.

        Returvärde:
            True om returen godkändes (ej fler returer än vad som hyrts ut),
            annars False.
        """
        if self.available < self.total:
            self.available += 1
            return True
        return False

    def is_available(self) -> bool:
        """Returnerar True om minst ett exemplar är ledigt."""
        return self.available > 0

    def get_status(self) -> dict:
        """
        Returnerar status som en dict.

        Returvärde:
            dict med nycklarna 'name', 'category', 'total', 'available', 'rented_out'
        """
        return {
            "name": self.name,
            "category": self.category,
            "total": self.total,
            "available": self.available,
            "rented_out": self.total - self.available
        }
