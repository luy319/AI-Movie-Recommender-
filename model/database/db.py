"""
db.py
================================================================
MariaDB data layer for the waste management app (mysql.connector).

All CRUD here is generic and driven by entities.py -- add a
table to that config and it's usable immediately without
touching this file.
================================================================
"""

import mysql.connector
from mysql.connector import Error as MySQLError

from entities import ENTITIES


def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        port=4467,
        user="root",
        password="Lulu",
        database="wastemanagementdb"
    )


def test_connection() -> tuple[bool, str | None]:
    """Used once at app startup to surface a clear error instead of
    letting every page crash if the DB is unreachable."""
    try:
        conn = get_connection()
        conn.close()
        return True, None
    except MySQLError as e:
        return False, str(e)


# ============================================================
# GENERIC CRUD (driven by entities.py)
# ============================================================

def fetch_all(entity_key, search=None, filters=None):
    """READ + search/filter for any entity. filters is {column: value}."""
    cfg = ENTITIES[entity_key]
    query = f"SELECT * FROM `{cfg['table']}` WHERE 1=1"
    params = []

    if search and cfg["search_fields"]:
        clauses = " OR ".join(f"`{f}` LIKE %s" for f in cfg["search_fields"])
        query += f" AND ({clauses})"
        params += [f"%{search}%"] * len(cfg["search_fields"])

    if filters:
        for col, val in filters.items():
            if val:
                query += f" AND `{col}` = %s"
                params.append(val)

    query += f" ORDER BY `{cfg['pk']}` DESC"

    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(query, params)
        rows = cur.fetchall()
        cur.close()
        return rows
    finally:
        conn.close()


def fetch_one(entity_key, pk_value):
    cfg = ENTITIES[entity_key]
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(f"SELECT * FROM `{cfg['table']}` WHERE `{cfg['pk']}` = %s", (pk_value,))
        row = cur.fetchone()
        cur.close()
        return row
    finally:
        conn.close()


def insert(entity_key, data: dict):
    """CREATE. Returns (success, error_message)."""
    cfg = ENTITIES[entity_key]
    cols = list(data.keys())
    placeholders = ", ".join(["%s"] * len(cols))
    col_list = ", ".join(f"`{c}`" for c in cols)
    query = f"INSERT INTO `{cfg['table']}` ({col_list}) VALUES ({placeholders})"

    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(query, [data[c] for c in cols])
        conn.commit()
        cur.close()
        return True, None
    except MySQLError as e:
        # Trigger SIGNALs (e.g. negative waste weight, truck under
        # maintenance) surface here as regular MySQL errors.
        return False, e.msg if hasattr(e, "msg") else str(e)
    finally:
        conn.close()


def update(entity_key, pk_value, data: dict):
    """UPDATE. Returns (success, error_message)."""
    cfg = ENTITIES[entity_key]
    set_clause = ", ".join(f"`{c}` = %s" for c in data.keys())
    query = f"UPDATE `{cfg['table']}` SET {set_clause} WHERE `{cfg['pk']}` = %s"

    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(query, list(data.values()) + [pk_value])
        conn.commit()
        cur.close()
        return True, None
    except MySQLError as e:
        return False, e.msg if hasattr(e, "msg") else str(e)
    finally:
        conn.close()


def delete(entity_key, pk_value):
    """DELETE. Returns (success, error_message) -- fails cleanly if a
    trigger or foreign key blocks it (e.g. a recycling center that
    still has routes pointing at it)."""
    cfg = ENTITIES[entity_key]
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(f"DELETE FROM `{cfg['table']}` WHERE `{cfg['pk']}` = %s", (pk_value,))
        conn.commit()
        cur.close()
        return True, None
    except MySQLError as e:
        return False, e.msg if hasattr(e, "msg") else str(e)
    finally:
        conn.close()


def fk_options(entity_key):
    """Return [(pk_value, display_label), ...] for populating a
    foreign-key dropdown, built from another entity's label_fields."""
    cfg = ENTITIES[entity_key]
    rows = fetch_all(entity_key)
    options = []
    for row in rows:
        label = " ".join(str(row[f]) for f in cfg["label_fields"])
        options.append((row[cfg["pk"]], label))
    return options


def label_for(entity_key, pk_value):
    """Human-readable label for a single row, used to display FK
    references in list tables instead of raw IDs."""
    if pk_value is None:
        return "—"
    row = fetch_one(entity_key, pk_value)
    if not row:
        return f"#{pk_value}"
    cfg = ENTITIES[entity_key]
    return " ".join(str(row[f]) for f in cfg["label_fields"])


# ============================================================
# DASHBOARD / HOME STATS
# ============================================================

def home_stats():
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        stats = {}
        for key, cfg in ENTITIES.items():
            cur.execute(f"SELECT COUNT(*) AS n FROM `{cfg['table']}`")
            stats[key] = cur.fetchone()["n"]

        cur.execute("SELECT COUNT(*) AS n FROM complaint WHERE Status IN ('Pending','In Progress')")
        stats["open_complaints"] = cur.fetchone()["n"]

        cur.execute("SELECT COUNT(*) AS n FROM truck WHERE Status = 'Available'")
        stats["available_trucks"] = cur.fetchone()["n"]

        cur.close()
        return stats
    finally:
        conn.close()


# ============================================================
# REPORTS -- built on the views already created in MariaDB
# ============================================================

def report_route_summary():
    """vw_RouteOperationalSummary: households + fleet per route."""
    return _select_view("vw_RouteOperationalSummary")


def report_unresolved_complaints():
    """vw_UnresolvedComplaints: open complaints with days pending."""
    return _select_view("vw_UnresolvedComplaints", order_by="DaysPending DESC")


def report_fleet_status():
    """vw_FleetStatusOverview: truck status + operational state."""
    return _select_view("vw_FleetStatusOverview")


def report_center_tonnage():
    """vw_CenterWasteTonnage: total waste + deliveries per center."""
    return _select_view("vw_CenterWasteTonnage", order_by="TotalWasteCollected DESC")


def report_household_complaint_scorecard():
    """vw_HouseholdComplaintScorecard: complaints logged per household."""
    return _select_view("vw_HouseholdComplaintScorecard", order_by="TotalComplaintsLogged DESC")


def report_complaints_by_type_status():
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT ComplaintType, Status, COUNT(ComplaintID) AS NumberOfComplaints
            FROM complaint
            GROUP BY ComplaintType, Status
            ORDER BY NumberOfComplaints DESC
        """)
        rows = cur.fetchall()
        cur.close()
        return rows
    finally:
        conn.close()


def report_deliveries_by_date():
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT DeliveryDate,
                   COUNT(DeliveryID) AS NumberOfDeliveries,
                   SUM(WasteWeight) AS TotalWasteDelivered
            FROM recyclingdelivery
            GROUP BY DeliveryDate
            ORDER BY DeliveryDate
        """)
        rows = cur.fetchall()
        cur.close()
        return rows
    finally:
        conn.close()


def _select_view(view_name, order_by=None):
    query = f"SELECT * FROM `{view_name}`"
    if order_by:
        query += f" ORDER BY {order_by}"
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(query)
        rows = cur.fetchall()
        cur.close()
        return rows
    finally:
        conn.close()