# Veckouppgift 1 – Testautomatisering och testverktyg 25 YHP

## Innehåll

### Uppgift 1 – Modellering av Dykarklubb (`uppgift1_dykarklubb/`)
Klassmodell för ett anmälningssystem för en dykarklubb.

**Klasser:**
- `Member` – kontaktuppgifter, betalning, uthyrd utrustning
- `Leader` (ärver Member) – certifiering, ansvarig för utflykter
- `Equipment` – klubbens utrustningssortiment
- `Excursion` – utflykt med plats, datum, ledare och deltagare
- `DivingClub` – koordinator för hela systemet

**Kör demo:**
```bash
cd uppgift1_dykarklubb
python demo.py
```

**Generera UML-diagram:**
```bash
python generate_uml.py
```

---

### Uppgift 2 – TDD: Vänerns Vänner (`uppgift2_vanerns_vanner/`)
Anmälningssystem för friluftsförening byggt med TDD (Red → Green → Refactor).

**Klasser:**
- `Item` – "dum" klass, ingen logik
- `Inventory` – klubbens inventarier, uthyrning
- `Excursion` – utflykt med medlemmar och uthyrda föremål

**Kör tester:**
```bash
cd uppgift2_vanerns_vanner
python -m pytest -v
```

**Testresultat:** 25/25 gröna ✅

---

## Köra allt på en gång

```bash
# Tester uppgift 2
cd uppgift2_vanerns_vanner
python -m pytest -v

# Demo uppgift 1
cd ../uppgift1_dykarklubb
python demo.py
```
