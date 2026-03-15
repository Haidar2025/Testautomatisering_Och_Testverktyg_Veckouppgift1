"""
demo.py
Kör ett litet scenario för att visa att systemet fungerar som tänkt.
Inget formellt test, bara en snabb smoke-test av alla klasser.
"""

from datetime import date
from diving_club import DivingClub
from leader import Leader
from member import Member


def main():
    print("=== Dykarklubb, Systemdemo ===\n")

    # Skapa klubben
    klubb = DivingClub("Djuphavsklubben")

    # Lägg till utrustning
    klubb.add_equipment("Våtdräkt M", "Våtdräkt", 5)
    klubb.add_equipment("Våtdräkt L", "Våtdräkt", 3)
    klubb.add_equipment("Syrgastub 12L", "Syrgastub", 10)

    print("--- Utrustningsstatus vid start ---")
    for status in klubb.get_all_equipment_status():
        print(f"  {status['name']}: {status['available']}/{status['total']} lediga")

    # Registrera en ledare
    ledare = Leader("Anna Svensson", "anna@dyk.se", "0700-111111", "PADI Divemaster")
    klubb.register_leader(ledare)

    # Skapa utflykter
    utflykt1 = klubb.create_excursion(
        "EX-001",
        "Kosterfjorden",
        date(2026, 6, 15),
        ledare,
        max_participants=10,
    )
    utflykt2 = klubb.create_excursion(
        "EX-002",
        "Gullmarsfjorden",
        date(2026, 7, 20),
        ledare,
        max_participants=8,
    )

    print("\n--- Kommande utflykter ---")
    for t in klubb.get_upcoming_excursions():
        info = t.get_info()
        print(f"  [{info['id']}] {info['location']} – {info['date']} "
              f"(Ledare: {info['leader']}, Platser kvar: {info['spots_left']})")

    # Anmäl medlemmar
    m1 = Member("Erik Larsson", "erik@mail.se", "0700-222222")
    m2 = Member("Sara Johansson", "sara@mail.se", "0700-333333")

    utflykt1.add_member(m1)
    utflykt1.add_member(m2)

    print("\n--- Deltagare på Kosterfjorden ---")
    for namn in utflykt1.get_participants():
        print(f"  {namn}")

    # Betalning
    m1.register_payment()
    print(f"\n{m1.name} har betalat: {m1.has_paid}")
    print(f"{m2.name} har betalat: {m2.has_paid}")

    # Hyr utrustning till Erik
    ok = klubb.rent_equipment_to_member("Våtdräkt M", m1)
    print(f"\nErik hyr Våtdräkt M: {'OK' if ok else 'Misslyckades'}")
    ok = klubb.rent_equipment_to_member("Syrgastub 12L", m1)
    print(f"Erik hyr Syrgastub 12L: {'OK' if ok else 'Misslyckades'}")

    print(f"Eriks hyrda utrustning: {m1.rented_gear}")
    print(f"Erik har ej returnerat grej: {m1.has_unreturned_gear()}")

    # Lämna tillbaka
    klubb.return_equipment_from_member("Syrgastub 12L", m1)
    print(f"\nEfter återlämning, Eriks utrustning: {m1.rented_gear}")

    # Sök utflykt på plats
    print("\n--- Sökning på 'fjorden' ---")
    resultat = klubb.search_excursions_by_location("fjorden")
    for t in resultat:
        print(f"  {t.location} ({t.date})")

    # Avboka Sara
    utflykt1.remove_member("Sara Johansson")
    print(f"\nEfter Sara avbokat, deltagare: {utflykt1.get_participants()}")
    print(f"Platser kvar på Kosterfjorden: {utflykt1.spots_left()}")

    print("\n=== Demo klar ===")


if __name__ == "__main__":
    main()
