"""
test_excursion.py
Testfall för klassen Excursion, skrivna med TDD (Red → Green → Refactor).
"""

import pytest
from excursion import Excursion


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture
def excursion():
    """Returnerar en tom Excursion."""
    return Excursion()


@pytest.fixture
def excursion_with_members(excursion):
    """Excursion med Anna och Björn inlagda."""
    excursion.add_member("Anna")
    excursion.add_member("Björn")
    return excursion


# ── get_members ───────────────────────────────────────────────────────────────

def test_get_members_returns_empty_list_when_no_members(excursion):
    assert excursion.get_members() == []


def test_get_members_returns_all_added_members(excursion_with_members):
    members = excursion_with_members.get_members()
    assert "Anna" in members
    assert "Björn" in members


def test_get_members_returns_strings(excursion_with_members):
    members = excursion_with_members.get_members()
    for m in members:
        assert isinstance(m, str)


# ── add_member ────────────────────────────────────────────────────────────────

def test_add_member_increases_member_count(excursion):
    # Arrange – tom utflykt
    # Act
    excursion.add_member("Cecilia")
    # Assert
    assert "Cecilia" in excursion.get_members()


def test_add_member_does_not_add_duplicate(excursion):
    # Arrange
    excursion.add_member("David")
    # Act – försök lägga till igen
    excursion.add_member("David")
    # Assert – ska fortfarande bara finnas en gång
    assert excursion.get_members().count("David") == 1


# ── remove_member ─────────────────────────────────────────────────────────────

def test_remove_member_removes_existing_member(excursion_with_members):
    # Act
    excursion_with_members.remove_member("Anna")
    # Assert
    assert "Anna" not in excursion_with_members.get_members()


def test_remove_member_does_not_crash_for_unknown_name(excursion):
    # Ska inte kasta exception
    excursion.remove_member("Okänd person")


def test_remove_member_does_not_affect_other_members(excursion_with_members):
    excursion_with_members.remove_member("Anna")
    assert "Björn" in excursion_with_members.get_members()


# ── register_item_rented ──────────────────────────────────────────────────────

def test_register_item_rented_tracks_rented_item(excursion_with_members):
    # Act
    excursion_with_members.register_item_rented("Anna", "Kajak")
    # Assert – Anna ska nu ha en ej återlämnad sak
    assert "Anna" in excursion_with_members.get_all_who_has_not_returned_items()


def test_register_item_rented_multiple_items_for_same_member(excursion_with_members):
    excursion_with_members.register_item_rented("Anna", "Kajak")
    excursion_with_members.register_item_rented("Anna", "Paddel")
    result = excursion_with_members.get_all_who_has_not_returned_items()
    assert "Anna" in result


# ── register_item_returned ────────────────────────────────────────────────────

def test_register_item_returned_removes_item_from_member(excursion_with_members):
    # Arrange – Anna hyr en kajak
    excursion_with_members.register_item_rented("Anna", "Kajak")
    # Act – Anna lämnar tillbaka
    excursion_with_members.register_item_returned("Anna", "Kajak")
    # Assert – Anna ska INTE längre stå med ej returnerade saker
    assert "Anna" not in excursion_with_members.get_all_who_has_not_returned_items()


def test_register_item_returned_only_removes_one_of_two_items(excursion_with_members):
    # Arrange – Anna hyr kajak och paddel
    excursion_with_members.register_item_rented("Anna", "Kajak")
    excursion_with_members.register_item_rented("Anna", "Paddel")
    # Act – lämnar tillbaka kajaken
    excursion_with_members.register_item_returned("Anna", "Kajak")
    # Assert – Anna har fortfarande paddeln kvar
    assert "Anna" in excursion_with_members.get_all_who_has_not_returned_items()


# ── get_all_who_has_not_returned_items ────────────────────────────────────────

def test_get_all_who_has_not_returned_items_returns_empty_when_all_returned(
    excursion_with_members,
):
    # Arrange – Anna hyr och lämnar tillbaka
    excursion_with_members.register_item_rented("Anna", "Kajak")
    excursion_with_members.register_item_returned("Anna", "Kajak")
    # Assert
    assert excursion_with_members.get_all_who_has_not_returned_items() == []


def test_get_all_who_has_not_returned_items_returns_only_those_with_items(
    excursion_with_members,
):
    # Arrange – Anna hyr, Björn gör det inte
    excursion_with_members.register_item_rented("Anna", "Kajak")
    # Assert
    result = excursion_with_members.get_all_who_has_not_returned_items()
    assert "Anna" in result
    assert "Björn" not in result


def test_get_all_who_has_not_returned_items_returns_list_of_strings(
    excursion_with_members,
):
    excursion_with_members.register_item_rented("Björn", "Ryggsäck")
    result = excursion_with_members.get_all_who_has_not_returned_items()
    for name in result:
        assert isinstance(name, str)
