"""
member.py
Representerar en person som anmält sig till dykarklubbens utflykter.
"""


class Member:
    """
    Håller kontaktuppgifter och betalningsstatus för en anmäld person.

    Egenskaper:
        name (str)         : Personens fullständiga namn
        email (str)        : E-postadress
        phone (str)        : Telefonnummer
        has_paid (bool)    : True om avgiften är betald
        rented_gear (list) : Lista med namn på uthyrd utrustning
    """

    def __init__(self, name: str, email: str, phone: str):
        self.name = name
        self.email = email
        self.phone = phone
        self.has_paid = False
        self.rented_gear: list[str] = []

    def register_payment(self):
        """Markerar att medlemmen har betalat avgiften."""
        self.has_paid = True

    def rent_equipment(self, item_name: str):
        """
        Registrerar att medlemmen hyr ett utrustningsföremål.

        Parametrar:
            item_name (str): Namn på föremålet, t.ex. 'Våtdräkt M'
        """
        self.rented_gear.append(item_name)

    def return_equipment(self, item_name: str) -> bool:
        """
        Registrerar att ett hyrt föremål lämnas tillbaka.

        Parametrar:
            item_name (str): Namn på föremålet som lämnas tillbaka.

        Returvärde:
            True om föremålet hittades och togs bort, annars False.
        """
        if item_name in self.rented_gear:
            self.rented_gear.remove(item_name)
            return True
        return False

    def has_unreturned_gear(self) -> bool:
        """Returnerar True om medlemmen fortfarande har outhämtad utrustning."""
        return len(self.rented_gear) > 0

    def get_contact_info(self) -> dict:
        """
        Returnerar kontaktuppgifterna som en dict.

        Returvärde:
            dict med nycklarna 'name', 'email', 'phone'
        """
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone
        }
