# Uppgift 1 – Modellering av Dykarklubb

## Scenario
Dykarklubb som anordnar utflykter under sommarhalvåret.
Systemet ska hantera anmälningar, betalning, utrustningsuthyrning och utflykter.

---

## Klassöversikt

### `Member`
En person som anmäler sig till utflykter.

| Egenskap | Typ | Beskrivning |
|----------|-----|-------------|
| `name`   | `str` | Fullständigt namn |
| `email` | `str` | E-postadress |
| `phone` | `str` | Telefonnummer |
| `has_paid` | `bool` | Om avgiften är betald |
| `rented_gear` | `list[str]` | Namn på uthyrd utrustning |

| Metod | Parametrar | Returvärde | Beskrivning |
|-------|------------|------------|-------------|
| `register_payment()` | – | `None` | Markerar att betalning skett |
| `rent_equipment(item_name)` | `str` | `None` | Registrerar uthyrning |
| `return_equipment(item_name)` | `str` | `bool` | Registrerar återlämning |
| `has_unreturned_gear()` | – | `bool` | Har ej returnerat? |
| `get_contact_info()` | – | `dict` | Returnerar kontaktuppgifter |

---

### `Leader` (ärver `Member`)
En ledare med huvudansvar för utflykter.

| Extra egenskap | Typ | Beskrivning |
|-------|-----|-------------|
| `certification` | `str` | Dykcertifiering, t.ex. "PADI Divemaster" |
| `assigned_trips` | `list[str]` | Utflykt-ID:n ledaren ansvarar för |

| Metod | Parametrar | Returvärde | Beskrivning |
|-------|------------|------------|-------------|
| `assign_to_excursion(excursion_id)` | `str` | `None` | Kopplar ledaren till utflykt |
| `remove_from_excursion(excursion_id)` | `str` | `bool` | Tar bort kopplingen |
| `get_assigned_trips()` | – | `list[str]` | Lista med tilldelade utflykts-ID:n |

---

### `Equipment`
Ett enskilt utrustningsföremål i klubbens sortiment.

| Egenskap | Typ | Beskrivning |
|----------|-----|-------------|
| `name` | `str` | Namn, t.ex. "Våtdräkt M" |
| `category` | `str` | Kategori, t.ex. "Våtdräkt" / "Syrgastub" |
| `total` | `int` | Totalt antal exemplar |
| `available` | `int` | Antal lediga exemplar |

| Metod | Parametrar | Returvärde | Beskrivning |
|-------|------------|------------|-------------|
| `rent_out()` | – | `bool` | Hyr ut ett exemplar |
| `return_item()` | – | `bool` | Tar emot ett återlämnat exemplar |
| `is_available()` | – | `bool` | Finns lediga exemplar? |
| `get_status()` | – | `dict` | Returnerar full statusinfo |

---

### `Excursion`
En bokningsbar dykutflykt.

| Egenskap | Typ | Beskrivning |
|----------|-----|-------------|
| `excursion_id` | `str` | Unikt ID |
| `location` | `str` | Plats, t.ex. "Kosterfjorden" |
| `date` | `date` | Datum utflykten äger rum |
| `leader` | `Leader` | Ansvarig ledare (obligatorisk) |
| `max_participants` | `int` | Maximalt antal deltagare |
| `members` | `list[Member]` | Anmälda deltagare |

| Metod | Parametrar | Returvärde | Beskrivning |
|-------|------------|------------|-------------|
| `add_member(member)` | `Member` | `bool` | Anmäler en deltagare |
| `remove_member(name)` | `str` | `bool` | Avbokar en deltagare |
| `get_participants()` | – | `list[str]` | Returnerar namn på alla deltagare |
| `is_full()` | – | `bool` | Är utflykten fullbokad? |
| `spots_left()` | – | `int` | Antal lediga platser |
| `get_info()` | – | `dict` | Returnerar utflyktsinformation |

---

### `DivingClub`
Koordinerar hela klubbens verksamhet.

| Egenskap | Typ | Beskrivning |
|----------|-----|-------------|
| `name`   | `str` | Klubbens namn |
| `equipment` | `dict[str, Equipment]` | Utrustningsregister |
| `excursions` | `dict[str, Excursion]` | Utflyktregister |
| `leaders` | `list[Leader]` | Registrerade ledare |

| Metod | Parametrar | Returvärde | Beskrivning |
|-------|------------|------------|-------------|
| `add_equipment(name, category, total)` | `str, str, int` | `None` | Lägger till utrustning |
| `rent_equipment_to_member(item_name, member)` | `str, Member` | `bool` | Hyr ut till en medlem |
| `return_equipment_from_member(item_name, member)` | `str, Member` | `bool` | Tar emot återlämning |
| `register_leader(leader)` | `Leader` | `None` | Registrerar en ledare |
| `create_excursion(...)` | se kod | `Excursion` | Skapar och sparar en utflykt |
| `search_excursions_by_location(location)` | `str` | `list[Excursion]` | Söker utflykter på plats |
| `get_upcoming_excursions()` | – | `list[Excursion]` | Framtida utflykter |
| `get_all_equipment_status()` | – | `list[dict]` | Status på all utrustning |

---

## Relationer mellan klasserna

```
DivingClub
├── equipment: dict[str, Equipment]   (komposition)
├── excursions: dict[str, Excursion]  (komposition)
└── leaders: list[Leader]             (aggregation)

Excursion
├── leader: Leader                    (aggregation – måste ha en ledare)
└── members: list[Member]             (aggregation)

Leader ──► Member                     (arv)
```

## Filstruktur

```
uppgift1_dykarklubb/
├── member.py       – Klass Member
├── leader.py       – Klass Leader (ärver Member)
├── equipment.py    – Klass Equipment
├── excursion.py    – Klass Excursion
├── diving_club.py  – Klass DivingClub (koordinator)
├── demo.py         – Körbart demo-script
└── README.md       – Denna fil
```

## Köra demon

```bash
cd uppgift1_dykarklubb
python demo.py
```
