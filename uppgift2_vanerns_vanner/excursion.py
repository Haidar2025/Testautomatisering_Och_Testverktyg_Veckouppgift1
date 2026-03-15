"""
excursion.py
Representerar en utflykt för Vänerns Vänner.
Håller koll på medlemmar och vilka saker de har hyrt.
"""


class Excursion:
    def __init__(self):
        # Nyckel = namn, värde = list med hyrda föremål (strängar)
        self._members: dict[str, list[str]] = {}

    def get_members(self) -> list[str]:
        """
        Returnerar lista med namnen på alla anmälda medlemmar.

        Returvärde:
            list[str] med namn
        """
        return list(self._members.keys())

    def add_member(self, name: str):
        """
        Lägger till en ny medlem i utflykten.

        Parametrar:
            name (str): Medlemmens namn
        """
        if name not in self._members:
            self._members[name] = []

    def remove_member(self, name: str):
        """
        Tar bort en medlem från utflykten.

        Parametrar:
            name (str): Medlemmens namn
        """
        if name in self._members:
            del self._members[name]

    def register_item_rented(self, member_name: str, item_name: str):
        """
        Registrerar att en medlem har hyrt ett föremål.

        Parametrar:
            member_name (str): Medlemmens namn
            item_name (str)  : Föremålets namn
        """
        if member_name in self._members:
            self._members[member_name].append(item_name)

    def register_item_returned(self, member_name: str, item_name: str):
        """
        Registrerar att en medlem har lämnat tillbaka ett föremål.

        Parametrar:
            member_name (str): Medlemmens namn
            item_name (str)  : Föremålets namn
        """
        if member_name in self._members:
            items = self._members[member_name]
            if item_name in items:
                items.remove(item_name)

    def get_all_who_has_not_returned_items(self) -> list[str]:
        """
        Returnerar lista med namn på alla medlemmar som INTE
        har lämnat tillbaka alla saker de hyrde.

        Returvärde:
            list[str] med namn
        """
        return [
            name
            for name, items in self._members.items()
            if len(items) > 0
        ]
