"""
generate_uml.py
Genererar ett UML Class Diagram (PNG) för dykarklubbens klassmodell.
Sparas som uml_diagram.png i samma mapp.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch

# ── Färger ──────────────────────────────────────────────────────────────────
COL_HEADER  = "#1a5276"   # mörkblå – klassnamn
COL_ATTR    = "#d6eaf8"   # ljusblå – egenskaper
COL_METHOD  = "#eaf4fb"   # väldigt ljusblå – metoder
COL_BORDER  = "#1a5276"
COL_DIVIDER = "#5dade2"
TEXT_HEADER = "white"
TEXT_BODY   = "#1a2a3a"

fig, ax = plt.subplots(figsize=(22, 15))
ax.set_xlim(0, 22)
ax.set_ylim(0, 15)
ax.axis("off")
fig.patch.set_facecolor("#f0f4f8")


# ── Hjälpfunktioner ──────────────────────────────────────────────────────────

def draw_class(ax, x, y, width, class_name, stereotype,
               attributes, methods, attr_h=0.38, meth_h=0.38):
    """
    Ritar en UML-klass-box med tre sektioner.
    Returnerar (box_x_center, header_bottom_y, total_height).
    """
    header_height = 0.70
    attr_section  = len(attributes) * attr_h + 0.20
    meth_section  = len(methods)    * meth_h + 0.20
    total         = header_height + attr_section + meth_section

    # ── Header ───────────────────────────────────────────────────────────────
    header = mpatches.FancyBboxPatch(
        (x, y - header_height), width, header_height,
        boxstyle="round,pad=0.03", linewidth=1.5,
        edgecolor=COL_BORDER, facecolor=COL_HEADER, zorder=3
    )
    ax.add_patch(header)

    if stereotype:
        ax.text(x + width / 2, y - 0.18, f"«{stereotype}»",
                ha="center", va="center", fontsize=7.5, color="#aed6f1",
                fontstyle="italic", zorder=4)
        name_y = y - 0.50
    else:
        name_y = y - header_height / 2

    ax.text(x + width / 2, name_y, class_name,
            ha="center", va="center", fontsize=10, fontweight="bold",
            color=TEXT_HEADER, zorder=4)

    # ── Egenskaper ───────────────────────────────────────────────────────────
    attr_top = y - header_height
    attr_box = mpatches.FancyBboxPatch(
        (x, attr_top - attr_section), width, attr_section,
        boxstyle="square,pad=0", linewidth=1.5,
        edgecolor=COL_BORDER, facecolor=COL_ATTR, zorder=3
    )
    ax.add_patch(attr_box)

    ax.text(x + 0.12, attr_top - 0.12, "egenskaper",
            ha="left", va="top", fontsize=7.5, color="#5d6d7e",
            fontstyle="italic", zorder=4)

    for i, attr in enumerate(attributes):
        ax.text(x + 0.18, attr_top - 0.28 - i * attr_h, f"▸ {attr}",
                ha="left", va="top", fontsize=8, color=TEXT_BODY,
                fontfamily="monospace", zorder=4)

    # ── Metoder ──────────────────────────────────────────────────────────────
    meth_top = attr_top - attr_section
    meth_box = mpatches.FancyBboxPatch(
        (x, meth_top - meth_section), width, meth_section,
        boxstyle="square,pad=0", linewidth=1.5,
        edgecolor=COL_BORDER, facecolor=COL_METHOD, zorder=3
    )
    ax.add_patch(meth_box)

    ax.text(x + 0.12, meth_top - 0.12, "metoder",
            ha="left", va="top", fontsize=7.5, color="#5d6d7e",
            fontstyle="italic", zorder=4)

    for i, meth in enumerate(methods):
        ax.text(x + 0.18, meth_top - 0.28 - i * meth_h, f"◆ {meth}",
                ha="left", va="top", fontsize=8, color=TEXT_BODY,
                fontfamily="monospace", zorder=4)

    # Dela av header/attr
    ax.plot([x, x + width], [attr_top, attr_top],
            color=COL_DIVIDER, linewidth=1.0, zorder=4)
    # Dela av attr/meth
    ax.plot([x, x + width], [meth_top, meth_top],
            color=COL_DIVIDER, linewidth=1.0, zorder=4)

    cx = x + width / 2
    return cx, y, total


def arrow(ax, x1, y1, x2, y2, style="->", color="#1a5276", label=""):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color,
                                lw=1.8, connectionstyle="arc3,rad=0.0"),
                zorder=5)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx + 0.12, my, label, fontsize=8, color=color,
                fontstyle="italic", zorder=6)


def inheritance_arrow(ax, x1, y1, x2, y2):
    """Tom triangelpil för arv."""
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(
                    arrowstyle="-|>",
                    color=COL_BORDER, lw=2.0,
                    mutation_scale=18,
                    connectionstyle="arc3,rad=0.0"
                ), zorder=5)


# ── Klassdata ────────────────────────────────────────────────────────────────

member_attrs = [
    "name : str",
    "email : str",
    "phone : str",
    "has_paid : bool",
    "rented_gear : list[str]",
]
member_methods = [
    "register_payment() → None",
    "rent_equipment(item_name: str) → None",
    "return_equipment(item_name: str) → bool",
    "has_unreturned_gear() → bool",
    "get_contact_info() → dict",
]

leader_attrs = [
    "certification : str",
    "assigned_trips : list[str]",
]
leader_methods = [
    "assign_to_excursion(excursion_id: str) → None",
    "remove_from_excursion(excursion_id: str) → bool",
    "get_assigned_trips() → list[str]",
]

equip_attrs = [
    "name : str",
    "category : str",
    "total : int",
    "available : int",
]
equip_methods = [
    "rent_out() → bool",
    "return_item() → bool",
    "is_available() → bool",
    "get_status() → dict",
]

exc_attrs = [
    "excursion_id : str",
    "location : str",
    "date : date",
    "leader : Leader",
    "max_participants : int",
    "members : list[Member]",
]
exc_methods = [
    "add_member(member: Member) → bool",
    "remove_member(name: str) → bool",
    "get_participants() → list[str]",
    "is_full() → bool",
    "spots_left() → int",
    "get_info() → dict",
]

club_attrs = [
    "name : str",
    "equipment : dict[str, Equipment]",
    "excursions : dict[str, Excursion]",
    "leaders : list[Leader]",
]
club_methods = [
    "add_equipment(name, category, total) → None",
    "rent_equipment_to_member(item, member) → bool",
    "return_equipment_from_member(item, member) → bool",
    "register_leader(leader: Leader) → None",
    "create_excursion(...) → Excursion",
    "search_excursions_by_location(loc) → list[Excursion]",
    "get_upcoming_excursions() → list[Excursion]",
    "get_all_equipment_status() → list[dict]",
]

# ── Rita klasserna ───────────────────────────────────────────────────────────
W_STD  = 5.6   # standardbredd
W_CLUB = 6.4   # DivingClub är lite bredare

# Member  – vänster mitten
cx_mem, ty_mem, h_mem = draw_class(
    ax, x=0.3, y=13.8, width=W_STD,
    class_name="Member", stereotype="",
    attributes=member_attrs, methods=member_methods
)

# Leader – under Member (arv)
cx_lea, ty_lea, h_lea = draw_class(
    ax, x=0.3, y=7.8, width=W_STD,
    class_name="Leader", stereotype="",
    attributes=leader_attrs, methods=leader_methods
)

# Equipment – höger övre
cx_eq, ty_eq, h_eq = draw_class(
    ax, x=8.0, y=13.8, width=W_STD,
    class_name="Equipment", stereotype="",
    attributes=equip_attrs, methods=equip_methods
)

# Excursion – höger undre
cx_exc, ty_exc, h_exc = draw_class(
    ax, x=8.0, y=8.4, width=W_STD,
    class_name="Excursion", stereotype="",
    attributes=exc_attrs, methods=exc_methods
)

# DivingClub – längst till höger
cx_club, ty_club, h_club = draw_class(
    ax, x=15.3, y=13.8, width=W_CLUB,
    class_name="DivingClub", stereotype="",
    attributes=club_attrs, methods=club_methods
)

# ── Relationspilar ────────────────────────────────────────────────────────────

# Arv: Leader → Member  (tom triangel uppåt)
inheritance_arrow(ax,
    x1=cx_lea, y1=ty_lea,            # Leader topp-mitten
    x2=cx_mem, y2=ty_mem - h_mem     # Member botten-mitten
)

# DivingClub ──komposition──► Equipment
arrow(ax,
    x1=15.3, y1=11.5,
    x2=8.0 + W_STD, y2=11.5,
    style="-|>", label="komposition\n(equipment)")

# DivingClub ──komposition──► Excursion
arrow(ax,
    x1=15.3, y1=9.8,
    x2=8.0 + W_STD, y2=7.0,
    style="-|>", label="komposition\n(excursions)")

# DivingClub ──aggregation──► Leader
arrow(ax,
    x1=15.3, y1=8.0,
    x2=0.3 + W_STD, y2=6.8,
    style="-|>", label="aggregation\n(leaders)")

# Excursion ──aggregation──► Member
arrow(ax,
    x1=8.0, y1=6.2,
    x2=0.3 + W_STD, y2=9.0,
    style="-|>", label="aggregation\n(members)")

# Excursion ──► Leader (ansvarig ledare)
arrow(ax,
    x1=8.0 + 1.5, y1=8.4,
    x2=0.3 + W_STD, y2=7.0,
    style="-|>", label="leader\n(ansvar)")

# ── Titel ────────────────────────────────────────────────────────────────────
ax.text(11, 14.75, "UML Class Diagram – Dykarklubb",
        ha="center", va="center", fontsize=15, fontweight="bold",
        color=COL_HEADER, zorder=6)

ax.text(11, 14.30,
        "Uppgift 1 – Modellering | Testautomatisering och testverktyg 25 YHP",
        ha="center", va="center", fontsize=9, color="#5d6d7e",
        fontstyle="italic", zorder=6)

# ── Spara ────────────────────────────────────────────────────────────────────
out = r"C:\BASE8\TestAutomatisering\Testautomatisering och testverktyg 25 YHP\uppgift1_dykarklubb\uml_diagram.png"
plt.tight_layout()
plt.savefig(out, dpi=180, bbox_inches="tight", facecolor=fig.get_facecolor())
print(f"UML-diagram sparat: {out}")
