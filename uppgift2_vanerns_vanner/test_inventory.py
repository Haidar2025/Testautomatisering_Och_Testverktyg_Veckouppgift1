"""
test_inventory.py
Testfall för klassen Inventory, skrivna med TDD (Red → Green → Refactor).
Varje test täcker ett acceptanskriterium.
"""

import pytest
from inventory import Inventory


# ── Fixtures ─────────────────────────────────────────────────────────────────

@pytest.fixture
def inventory():
    """Returnerar ett tomt Inventory-objekt."""
    return Inventory()


@pytest.fixture
def inventory_with_kayak(inventory):
    """Inventory med en kajak (3 exemplar, 150 kr/dag)."""
    inventory.set_item("Kajak", 150.0, 3)
    return inventory


# ── set_item ──────────────────────────────────────────────────────────────────

def test_set_item_adds_item_to_inventory(inventory):
    # Arrange – tomt lager
    # Act
    inventory.set_item("Ryggsäck", 50.0, 5)
    # Assert
    assert inventory.get_amount_left("Ryggsäck") == 5


def test_set_item_updates_existing_item(inventory):
    # Arrange
    inventory.set_item("Ryggsäck", 50.0, 5)
    # Act – uppdatera till nytt antal
    inventory.set_item("Ryggsäck", 50.0, 10)
    # Assert
    assert inventory.get_amount_left("Ryggsäck") == 10


def test_set_item_stores_correct_rent_price(inventory):
    # Arrange + Act
    inventory.set_item("Kajak", 150.0, 3)
    # Assert – kolla priset via det interna item-objektet
    assert inventory._items["Kajak"].rent_price == 150.0


# ── rent ─────────────────────────────────────────────────────────────────────

def test_rent_decreases_amount_by_one(inventory_with_kayak):
    # Arrange – 3 kajaker finns
    # Act
    inventory_with_kayak.rent("Kajak")
    # Assert
    assert inventory_with_kayak.get_amount_left("Kajak") == 2


def test_rent_returns_true_when_item_is_available(inventory_with_kayak):
    # Arrange + Act
    result = inventory_with_kayak.rent("Kajak")
    # Assert
    assert result is True


def test_rent_returns_false_when_item_does_not_exist(inventory):
    # Arrange – ingenting i lagret
    # Act
    result = inventory.rent("Kanot")
    # Assert
    assert result is False


def test_rent_returns_false_when_no_items_left(inventory):
    # Arrange – bara ett exemplar
    inventory.set_item("Ficklampa", 20.0, 1)
    inventory.rent("Ficklampa")   # hyr ut det enda
    # Act
    result = inventory.rent("Ficklampa")
    # Assert
    assert result is False


def test_rent_all_items_leaves_zero_left(inventory_with_kayak):
    # Arrange – 3 kajaker
    for _ in range(3):
        inventory_with_kayak.rent("Kajak")
    # Assert
    assert inventory_with_kayak.get_amount_left("Kajak") == 0


# ── get_amount_left ───────────────────────────────────────────────────────────

def test_get_amount_left_returns_correct_initial_amount(inventory_with_kayak):
    assert inventory_with_kayak.get_amount_left("Kajak") == 3


def test_get_amount_left_returns_zero_for_unknown_item(inventory):
    assert inventory.get_amount_left("Okänt föremål") == 0
