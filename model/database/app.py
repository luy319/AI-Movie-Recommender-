import streamlit as st
from datetime import date

import db
from entities import ENTITIES

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Sanitation Connect",
    page_icon="M",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# DB CONNECTION CHECK
# ------------------------------------------------------------
# Checked once per session (not on every rerun, which would spam
# a "connected" message on every click) so a bad connection fails
# loudly and clearly instead of every page below throwing its own
# confusing error.
# ============================================================

if "db_ok" not in st.session_state:
    ok, err = db.test_connection()
    st.session_state.db_ok = ok
    st.session_state.db_err = err

if not st.session_state.db_ok:
    st.error(f"Database connection failed: {st.session_state.db_err}")
    st.stop()


# ============================================================
# HTML RENDER HELPER
# ------------------------------------------------------------
# Streamlit's markdown renderer treats any line indented by 4+
# spaces as a preformatted code block, so nested HTML has to have
# its indentation stripped before being handed to st.markdown.
# ============================================================

def render_html(html: str) -> None:
    lines = [line.strip() for line in html.strip("\n").splitlines()]
    st.markdown("\n".join(lines), unsafe_allow_html=True)


# ============================================================
# CUSTOM CSS
# ============================================================

render_html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');

:root {
    --forest: #1E4B3D;
    --forest-deep: #12332A;
    --gold: #C99A2E;
    --gold-soft: #EFDDA8;
    --brick: #A63D2E;
    --ink: #1B1B18;
    --paper: #F6F2EA;
    --sage: #E1E7DE;
    --line: rgba(27,27,24,0.12);
}

.stApp {
    background: var(--paper);
    color: var(--ink);
}

.block-container {
    max-width: 1250px;
    padding: 35px 5% 70px 5%;
}

#MainMenu { visibility: hidden; }
header { visibility: hidden; }
footer { visibility: hidden; }

.stButton > button {
    border-radius: 10px;
    border: none;
    min-height: 40px;
    font-family: 'IBM Plex Sans', sans-serif;
    font-weight: 600;
}

.stButton > button[kind="primary"] {
    background: var(--forest);
    color: white;
}

.stButton > button:hover { border-color: var(--gold); }

.stTextInput input,
.stTextArea textarea,
.stSelectbox select,
.stNumberInput input,
.stDateInput input {
    border-radius: 10px !important;
    border: 1px solid var(--line) !important;
    background: white !important;
}

.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0 20px;
}

.logo {
    display: flex;
    align-items: center;
    gap: 11px;
    font-family: 'Fraunces', serif;
    font-weight: 600;
    font-size: 20px;
    color: var(--forest-deep);
}

.logo-box {
    width: 42px;
    height: 42px;
    border-radius: 50%;
    background: var(--forest);
    color: var(--gold);
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Fraunces', serif;
    font-weight: 700;
    font-size: 21px;
    border: 2px solid var(--gold);
}

.nav-text {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    color: #77776f;
}

.section-title {
    margin: 30px 0 16px;
    font-family: 'Fraunces', serif;
    font-size: 24px;
    font-weight: 600;
    color: var(--forest-deep);
}

.dashboard-header {
    background: var(--forest);
    color: white;
    border-radius: 18px;
    padding: 30px 35px;
    margin-bottom: 24px;
}

.dashboard-header h1 {
    font-family: 'Fraunces', serif;
    margin: 0 0 6px;
    font-size: 28px;
}

.dashboard-header p {
    color: #d7e2dc;
    margin: 0;
    font-size: 13px;
}

.dashboard-card {
    background: white;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 20px 22px;
    margin-bottom: 10px;
}

.dashboard-card h3 {
    font-family: 'Fraunces', serif;
    color: var(--forest-deep);
    margin-top: 0;
    margin-bottom: 6px;
    font-size: 17px;
}

.dashboard-card p {
    color: #52635b;
    font-size: 13px;
    line-height: 1.7;
    margin: 0;
}

.stat-card {
    background: white;
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 20px;
}

.stat-number {
    font-family: 'Fraunces', serif;
    font-size: 28px;
    color: var(--forest);
    font-weight: 600;
}

.stat-label {
    color: #77776f;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: .04em;
}

.entity-tile {
    background: white;
    border: 1px solid var(--line);
    border-radius: 15px;
    padding: 18px;
    text-align: center;
    min-height: 90px;
}

.entity-tile h4 {
    font-family: 'Fraunces', serif;
    color: var(--forest-deep);
    margin: 0 0 4px;
    font-size: 15px;
}

.entity-tile .count {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    color: #8a8a80;
}

.status-badge {
    display: inline-block;
    background: var(--gold-soft);
    color: #715611;
    padding: 5px 11px;
    border-radius: 20px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 10px;
    font-weight: 600;
}

</style>
""")


# ============================================================
# SESSION STATE
# ============================================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "mode" not in st.session_state:
    st.session_state.mode = "list"

if "edit_pk" not in st.session_state:
    st.session_state.edit_pk = None


# ============================================================
# NAVBAR
# ============================================================

def navbar():
    render_html("""
    <div class="navbar">
        <div class="logo">
            <div class="logo-box">M</div>
            SANITATION CONNECT
        </div>
        <div class="nav-text">
            MUNICIPAL WASTE MANAGEMENT SYSTEM
        </div>
    </div>
    """)

    entity_keys = list(ENTITIES.keys())
    labels = [ENTITIES[k]["label"] for k in entity_keys]

    nav1, nav2, nav3 = st.columns([1, 3, 1])

    with nav1:
        if st.button("Home", width="stretch"):
            st.session_state.page = "home"
            st.session_state.mode = "list"
            st.rerun()

    with nav2:
        placeholder = "Manage an entity..."
        options = [placeholder] + labels
        current_index = 0
        if st.session_state.page in entity_keys:
            current_index = labels.index(ENTITIES[st.session_state.page]["label"]) + 1
        choice = st.selectbox(
            "Manage",
            options,
            index=current_index,
            label_visibility="collapsed",
            key="entity_nav"
        )
        if choice != placeholder:
            chosen_key = entity_keys[labels.index(choice)]
            if chosen_key != st.session_state.page:
                st.session_state.page = chosen_key
                st.session_state.mode = "list"
                st.rerun()

    with nav3:
        if st.button("Reports", width="stretch"):
            st.session_state.page = "reports"
            st.rerun()


# ============================================================
# HOME
# ============================================================

def home():

    navbar()

    render_html("""
    <div class="dashboard-header">
        <h1>Municipal Waste Management</h1>
        <p>Manage households, routes, employees, trucks, and recycling operations.</p>
    </div>
    """)

    stats = db.home_stats()

    s1, s2, s3, s4 = st.columns(4)
    with s1:
        render_html(f"""
        <div class="stat-card">
            <div class="stat-number">{stats['household']}</div>
            <div class="stat-label">Households</div>
        </div>
        """)
    with s2:
        render_html(f"""
        <div class="stat-card">
            <div class="stat-number">{stats['collectionroute']}</div>
            <div class="stat-label">Routes</div>
        </div>
        """)
    with s3:
        render_html(f"""
        <div class="stat-card">
            <div class="stat-number">{stats['available_trucks']}/{stats['truck']}</div>
            <div class="stat-label">Trucks Available</div>
        </div>
        """)
    with s4:
        render_html(f"""
        <div class="stat-card">
            <div class="stat-number">{stats['open_complaints']}</div>
            <div class="stat-label">Open Complaints</div>
        </div>
        """)

    st.markdown('<div class="section-title">Manage entities</div>', unsafe_allow_html=True)

    entity_keys = list(ENTITIES.keys())
    for row_start in range(0, len(entity_keys), 3):
        row_keys = entity_keys[row_start:row_start + 3]
        cols = st.columns(3)
        for col, key in zip(cols, row_keys):
            cfg = ENTITIES[key]
            with col:
                render_html(f"""
                <div class="entity-tile">
                    <h4>{cfg['label']}</h4>
                    <div class="count">{stats[key]} record(s)</div>
                </div>
                """)
                if st.button(f"Open {cfg['label']}", key=f"open_{key}", width="stretch"):
                    st.session_state.page = key
                    st.session_state.mode = "list"
                    st.rerun()


# ============================================================
# GENERIC ENTITY LIST (search + filter + CRUD entry points)
# ============================================================

def _filter_select(label, id_label_pairs, key):
    """A selectbox that returns the real id (or None for 'All'),
    avoiding label collisions that a dict-based reverse lookup could hit."""
    ids = [None] + [pair[0] for pair in id_label_pairs]
    label_map = {None: "All"}
    label_map.update({pair[0]: pair[1] for pair in id_label_pairs})
    return st.selectbox(label, ids, format_func=lambda x: label_map[x], key=key)


def entity_list(entity_key):
    cfg = ENTITIES[entity_key]

    render_html(f"""
    <div class="dashboard-header">
        <h1>{cfg['label']}</h1>
        <p>Search, filter, add, edit, or remove records.</p>
    </div>
    """)

    if st.button(f"+ Add {cfg['singular']}", type="primary", key=f"add_{entity_key}"):
        st.session_state.mode = "add"
        st.rerun()

    search = ""
    filters = {}

    toolbar_cols = st.columns(
        (1 if cfg["search_fields"] else 0) + len(cfg["filter_fields"]) or 1
    )
    idx = 0

    if cfg["search_fields"]:
        with toolbar_cols[idx]:
            search = st.text_input("Search", key=f"search_{entity_key}", placeholder="Search...")
        idx += 1

    for f in cfg["filter_fields"]:
        col_def = next(c for c in cfg["columns"] if c["name"] == f)
        with toolbar_cols[idx]:
            if col_def["type"] == "fk":
                options = db.fk_options(col_def["fk_entity"])
                chosen = _filter_select(col_def["label"], options, key=f"filter_{entity_key}_{f}")
            else:  # select
                options = [(o, o) for o in col_def["options"]]
                chosen = _filter_select(col_def["label"], options, key=f"filter_{entity_key}_{f}")
            if chosen is not None:
                filters[f] = chosen
        idx += 1

    rows = db.fetch_all(entity_key, search=search or None, filters=filters)
    st.caption(f"{len(rows)} record(s) match your search/filter.")

    for row in rows:
        parts = []
        for col in cfg["columns"]:
            if col["type"] == "fk":
                value = db.label_for(col["fk_entity"], row[col["name"]])
            else:
                value = row[col["name"]] if row[col["name"]] is not None else "—"
            parts.append(f"<strong>{col['label']}:</strong> {value}")

        render_html(f"""
        <div class="dashboard-card">
            <h3>{cfg['singular']} #{row[cfg['pk']]}</h3>
            <p>{" &nbsp;·&nbsp; ".join(parts)}</p>
        </div>
        """)

        c1, c2, _ = st.columns([1, 1, 4])
        with c1:
            if st.button("Edit", key=f"edit_{entity_key}_{row[cfg['pk']]}", width="stretch"):
                st.session_state.mode = "edit"
                st.session_state.edit_pk = row[cfg["pk"]]
                st.rerun()
        with c2:
            if st.button("Delete", key=f"del_{entity_key}_{row[cfg['pk']]}", width="stretch"):
                ok, err = db.delete(entity_key, row[cfg["pk"]])
                if ok:
                    st.success(f"{cfg['singular']} deleted.")
                    st.rerun()
                else:
                    st.error(f"Could not delete: {err}")


# ============================================================
# GENERIC ADD / EDIT FORM
# ============================================================

def entity_form(entity_key, mode):
    cfg = ENTITIES[entity_key]

    row = None
    if mode == "edit":
        row = db.fetch_one(entity_key, st.session_state.edit_pk)
        if not row:
            st.error(f"{cfg['singular']} not found.")
            st.session_state.mode = "list"
            st.rerun()

    render_html(f"""
    <div class="dashboard-header">
        <h1>{'Edit' if mode == 'edit' else 'Add'} {cfg['singular']}</h1>
        <p>{'Update the details below.' if mode == 'edit' else 'Fill in the details to create a new record.'}</p>
    </div>
    """)

    with st.form(f"form_{entity_key}_{mode}"):
        values = {}

        for col in cfg["columns"]:
            current = row[col["name"]] if row else None
            field_key = f"f_{entity_key}_{mode}_{col['name']}"

            if col["type"] == "text":
                values[col["name"]] = st.text_input(col["label"], value=current or "", key=field_key)

            elif col["type"] == "textarea":
                values[col["name"]] = st.text_area(col["label"], value=current or "", key=field_key)

            elif col["type"] == "number":
                if "step" in col:
                    step = float(col["step"])
                    default = float(current) if current not in (None, "") else 0.0
                    values[col["name"]] = st.number_input(col["label"], value=default, step=step, key=field_key)
                else:
                    default = int(current) if current not in (None, "") else 0
                    values[col["name"]] = st.number_input(col["label"], value=default, step=1, key=field_key)

            elif col["type"] == "date":
                default_date = current if isinstance(current, date) else date.today()
                values[col["name"]] = st.date_input(col["label"], value=default_date, key=field_key)

            elif col["type"] == "select":
                options = col["options"]
                idx = options.index(current) if current in options else 0
                values[col["name"]] = st.selectbox(col["label"], options, index=idx, key=field_key)

            elif col["type"] == "fk":
                options = db.fk_options(col["fk_entity"])
                if not options:
                    st.warning(f"No {col['label']} records exist yet — create one first.")
                    values[col["name"]] = None
                else:
                    ids = [o[0] for o in options]
                    label_map = {o[0]: o[1] for o in options}
                    idx = ids.index(current) if current in ids else 0
                    values[col["name"]] = st.selectbox(
                        col["label"], ids, index=idx,
                        format_func=lambda x: label_map.get(x, x), key=field_key
                    )

        submitted = st.form_submit_button("Save")

    if submitted:
        missing = [c["label"] for c in cfg["columns"] if c["required"] and not values.get(c["name"]) and values.get(c["name"]) != 0]
        if missing:
            st.error(f"Required: {', '.join(missing)}")
        else:
            data = {}
            for col in cfg["columns"]:
                v = values[col["name"]]
                if col["type"] == "date":
                    v = str(v)
                data[col["name"]] = v

            if mode == "add":
                ok, err = db.insert(entity_key, data)
                action = "added"
            else:
                ok, err = db.update(entity_key, row[cfg["pk"]], data)
                action = "updated"

            if ok:
                st.success(f"{cfg['singular']} {action} successfully.")
                st.session_state.mode = "list"
                st.rerun()
            else:
                st.error(f"Could not save: {err}")

    if st.button("Cancel", key=f"cancel_{entity_key}_{mode}"):
        st.session_state.mode = "list"
        st.rerun()


# ============================================================
# ENTITY PAGE ROUTER
# ============================================================

def entity_page(entity_key):
    navbar()
    mode = st.session_state.mode
    if mode == "add":
        entity_form(entity_key, "add")
    elif mode == "edit":
        entity_form(entity_key, "edit")
    else:
        entity_list(entity_key)


# ============================================================
# REPORTS
# ============================================================

def reports():

    navbar()

    render_html("""
    <div class="dashboard-header">
        <h1>Reports</h1>
        <p>Aggregate views across routes, complaints, fleet status, and recycling deliveries.</p>
    </div>
    """)

    st.markdown('<div class="section-title">Households per route</div>', unsafe_allow_html=True)
    route_summary = db.report_route_summary()
    if route_summary:
        st.bar_chart({r["RouteName"]: r["TotalHouseholds"] for r in route_summary})
    else:
        st.info("No route data yet.")

    st.markdown('<div class="section-title">Unresolved complaints</div>', unsafe_allow_html=True)
    unresolved = db.report_unresolved_complaints()
    if unresolved:
        st.dataframe(
            [
                {
                    "Household": c["HouseholdName"],
                    "Type": c["ComplaintType"],
                    "Description": c["Description"],
                    "Filed": c["ComplaintDate"],
                    "Days Pending": c["DaysPending"],
                }
                for c in unresolved
            ],
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No unresolved complaints.")

    st.markdown('<div class="section-title">Complaints by type &amp; status</div>', unsafe_allow_html=True)
    by_type_status = db.report_complaints_by_type_status()
    if by_type_status:
        chart_data = {f'{c["ComplaintType"]} — {c["Status"]}': c["NumberOfComplaints"] for c in by_type_status}
        st.bar_chart(chart_data)
    else:
        st.info("No complaints logged yet.")

    st.markdown('<div class="section-title">Fleet status</div>', unsafe_allow_html=True)
    fleet = db.report_fleet_status()
    if fleet:
        st.dataframe(
            [
                {
                    "Truck": t["RegistrationNumber"],
                    "Capacity (tons)": t["Capacity"],
                    "Status": t["Status"],
                    "Operational State": t["OperationalState"],
                }
                for t in fleet
            ],
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No trucks recorded yet.")

    st.markdown('<div class="section-title">Waste received by recycling center (kg)</div>', unsafe_allow_html=True)
    tonnage = db.report_center_tonnage()
    if tonnage:
        st.bar_chart({c["CenterName"]: (c["TotalWasteCollected"] or 0) for c in tonnage})
    else:
        st.info("No delivery data yet.")

    st.markdown('<div class="section-title">Deliveries by date</div>', unsafe_allow_html=True)
    deliveries = db.report_deliveries_by_date()
    if deliveries:
        st.dataframe(
            [
                {
                    "Date": d["DeliveryDate"],
                    "Deliveries": d["NumberOfDeliveries"],
                    "Total weight (kg)": d["TotalWasteDelivered"],
                }
                for d in deliveries
            ],
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No deliveries recorded yet.")

    st.markdown('<div class="section-title">Complaints per household</div>', unsafe_allow_html=True)
    scorecard = db.report_household_complaint_scorecard()
    if scorecard:
        st.dataframe(
            [
                {
                    "Household": h["HouseholdName"],
                    "Route": h["RouteName"],
                    "Complaints Logged": h["TotalComplaintsLogged"],
                }
                for h in scorecard
            ],
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No household data yet.")


# ============================================================
# MAIN ROUTER
# ============================================================

if st.session_state.page == "home":
    home()
elif st.session_state.page == "reports":
    reports()
elif st.session_state.page in ENTITIES:
    entity_page(st.session_state.page)
else:
    st.session_state.page = "home"
    st.rerun()