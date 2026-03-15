"""
excursion.py
Representerar en dykutflykt med datum, plats, ansvarig ledare och deltagare.
"""

from datetime import date
from member import Member
from leader import Leader


class Excursion:
    """
    En bokningsbar dykutflykt.

    Egenskaper:
        excursion_id (str)    : Unikt ID för utflykten
        location (str)        : Plats, t.ex. 'Kosterfjorden'
        date (date)           : Datum utflykten äger rum
        max_participants (int): Max antal deltagare
        leader (Leader)       : Ansvarig ledare (måste finnas)
        members (list)        : Lista med anmälda Member-objekt
    """

    def __init__(
        self,
        excursion_id: str,
        location: str,
        excursion_date: date,
        leader: Leader,
        max_participants: int = 20,
    ):
        self.excursion_id = excursion_id
        self.location = location
        self.date = excursion_date
        self.leader = leader
        self.max_participants = max_participants
        self.members: list[Member] = []
        # Koppla ledaren till den här utflykten
        leader.assign_to_excursion(excursion_id)

    def add_member(self, member: Member) -> bool:
        """
        Anmäler en person till utflykten.

        Parametrar:
            member (Member): Personen som ska anmälas

        Returvärde:
            True om anmälan lyckades, False om utflykten är full
            eller personen redan är anmäld
        """
        if len(self.members) >= self.max_participants:
            return False
        if any(m.name == member.name for m in self.members):
            return False
        self.members.append(member)
        return True

    def remove_member(self, name: str) -> bool:
        """
        Avbokar en person från utflykten.

        Parametrar:
            name (str): Personens namn

        Returvärde:
            True om avbokning lyckades, annars False
        """
        for member in self.members:
            if member.name == name:
                self.members.remove(member)
                return True
        return False

    def get_participants(self) -> list[str]:
        """
        Returnerar en lista med namnen på alla anmälda deltagare.

        Returvärde:
            list[str] med namnen
        """
        return [m.name for m in self.members]

    def is_full(self) -> bool:
        """Returnerar True om utflykten är fullbokad."""
        return len(self.members) >= self.max_participants

    def spots_left(self) -> int:
        """Returnerar antalet lediga platser."""
        return self.max_participants - len(self.members)

    def get_info(self) -> dict:
        """
        Returnerar utflyktsinformation som en dict.

        Returvärde:
            dict med nycklarna 'id', 'location', 'date', 'leader',
            'participants', 'spots_left'
        """
        return {
            "id": self.excursion_id,
            "location": self.location,
            "date": str(self.date),
            "leader": self.leader.name,
            "participants": len(self.members),
            "spots_left": self.spots_left()
        }
