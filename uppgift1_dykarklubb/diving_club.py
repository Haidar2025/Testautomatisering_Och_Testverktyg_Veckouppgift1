"""
diving_club.py
Huvudklass som samlar alla delar av dykarklubbens system.
Håller register över utrustning, utflykter och ledare.
"""

from datetime import date
from equipment import Equipment
from excursion import Excursion
from leader import Leader
from member import Member


class DivingClub:
    """
    Koordinerar hela dykarklubbens verksamhet.

    Egenskaper:
        name (str)           : Klubbens namn
        equipment (dict)     : Nyckel = utrustningens namn, värde = Equipment-objekt
        excursions (dict)    : Nyckel = utflykt-ID, värde = Excursion-objekt
        leaders (list)       : Lista med registrerade ledare
    """

    def __init__(self, name: str):
        self.name = name
        self.equipment: dict[str, Equipment] = {}
        self.excursions: dict[str, Excursion] = {}
        self.leaders: list[Leader] = []

    # ──────────────────────────────────────────────
    # Utrustning
    # ──────────────────────────────────────────────

    def add_equipment(self, name: str, category: str, total: int):
        """
        Lägger till ett nytt utrustningsföremål i klubbens sortiment.

        Parametrar:
            name (str)     : Namn på föremålet
            category (str) : Kategori, t.ex. 'Våtdräkt'
            total (int)    : Antal exemplar
        """
        self.equipment[name] = Equipment(name, category, total)

    def rent_equipment_to_member(self, item_name: str, member: Member) -> bool:
        """
        Hyr ut ett föremål till en given medlem.

        Parametrar:
            item_name (str)  : Namn på föremålet
            member (Member)  : Personen som hyr

        Returvärde:
            True om uthyrningen gick bra, annars False
        """
        item = self.equipment.get(item_name)
        if item and item.rent_out():
            member.rent_equipment(item_name)
            return True
        return False

    def return_equipment_from_member(self, item_name: str, member: Member) -> bool:
        """
        Tar emot ett återlämnat föremål från en given medlem.

        Parametrar:
            item_name (str)  : Namn på föremålet
            member (Member)  : Personen som lämnar tillbaka

        Returvärde:
            True om returen registrerades, annars False
        """
        item = self.equipment.get(item_name)
        if item and member.return_equipment(item_name):
            item.return_item()
            return True
        return False

    # ──────────────────────────────────────────────
    # Ledare
    # ──────────────────────────────────────────────

    def register_leader(self, leader: Leader):
        """
        Lägger till en ledare i klubbens register.

        Parametrar:
            leader (Leader): Ledaren som ska registreras
        """
        self.leaders.append(leader)

    # ──────────────────────────────────────────────
    # Utflykter
    # ──────────────────────────────────────────────

    def create_excursion(
        self,
        excursion_id: str,
        location: str,
        excursion_date: date,
        leader: Leader,
        max_participants: int = 20,
    ) -> Excursion:
        """
        Skapar och registrerar en ny utflykt.

        Parametrar:
            excursion_id (str)     : Unikt ID för utflykten
            location (str)         : Plats
            excursion_date (date)  : Datum
            leader (Leader)        : Ansvarig ledare
            max_participants (int) : Max antal deltagare (standard 20)

        Returvärde:
            Det nyskapade Excursion-objektet
        """
        trip = Excursion(excursion_id, location, excursion_date, leader, max_participants)
        self.excursions[excursion_id] = trip
        return trip

    def search_excursions_by_location(self, location: str) -> list[Excursion]:
        """
        Söker efter utflykter på en specifik plats (skiftlägesokänsligt).

        Parametrar:
            location (str): Platsen att söka efter

        Returvärde:
            list[Excursion] med matchande utflykter
        """
        query = location.lower().strip()
        return [
            trip for trip in self.excursions.values()
            if query in trip.location.lower()
        ]

    def get_upcoming_excursions(self) -> list[Excursion]:
        """
        Returnerar alla framtida utflykter (datum >= idag).

        Returvärde:
            list[Excursion] sorterad på datum
        """
        today = date.today()
        upcoming = [t for t in self.excursions.values() if t.date >= today]
        return sorted(upcoming, key=lambda t: t.date)

    def get_all_equipment_status(self) -> list[dict]:
        """
        Returnerar status på all utrustning.

        Returvärde:
            list[dict] – varje dict från Equipment.get_status()
        """
        return [item.get_status() for item in self.equipment.values()]
