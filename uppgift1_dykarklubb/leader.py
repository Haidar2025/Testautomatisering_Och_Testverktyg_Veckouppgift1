"""
leader.py
Representerar en ledare med huvudansvar för en utflykt.
Ärver från Member och lägger till ledarskapsinformation.
"""

from member import Member


class Leader(Member):
    """
    En klubbmedlem med ledarroll för utflykter.

    Extra egenskaper utöver Member:
        certification (str): Typ av dykcertifiering ledaren har, t.ex. 'PADI Divemaster'
        assigned_trips (list): Lista med utflykt-ID där ledaren är ansvarig
    """

    def __init__(self, name: str, email: str, phone: str, certification: str):
        super().__init__(name, email, phone)
        self.certification = certification
        self.assigned_trips: list[str] = []

    def assign_to_excursion(self, excursion_id: str):
        """
        Tilldelar ledaren ansvar för en specifik utflykt.

        Parametrar:
            excursion_id (str): Unikt ID för utflykten
        """
        if excursion_id not in self.assigned_trips:
            self.assigned_trips.append(excursion_id)

    def remove_from_excursion(self, excursion_id: str) -> bool:
        """
        Tar bort ledarens tilldelning från en utflykt.

        Parametrar:
            excursion_id (str): Utflyktens ID

        Returvärde:
            True om borttaget, annars False
        """
        if excursion_id in self.assigned_trips:
            self.assigned_trips.remove(excursion_id)
            return True
        return False

    def get_assigned_trips(self) -> list[str]:
        """Returnerar lista med ID:n för alla utflykter ledaren ansvarar för."""
        return list(self.assigned_trips)
