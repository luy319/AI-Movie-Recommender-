"""
entities.py
================================================================
Single source of truth describing every table the app manages.

Rather than hand-write near-identical CRUD routes/templates for
each of the 9 tables, the app reads this config and drives one
generic list/add/edit/delete flow off it. Add a new dict here
and the whole app (nav, list page, search/filter, add/edit form)
picks it up automatically -- no new routes or templates needed.

Column "type" values understood by the generic form/list:
    text      -> <input type="text">
    textarea  -> <textarea>
    number    -> <input type="number">
    date      -> <input type="date">
    select    -> <select> with a fixed "options" list
    fk        -> <select> populated from another entity's rows
                 (needs "fk_entity" pointing at its key below)
================================================================
"""

ENTITIES = {

    "truck": {
        "table": "truck",
        "pk": "TruckID",
        "label": "Trucks",
        "singular": "Truck",
        "label_fields": ["RegistrationNumber"],
        "columns": [
            {"name": "RegistrationNumber", "label": "Registration No.", "type": "text", "required": True},
            {"name": "Capacity", "label": "Capacity (tons)", "type": "number", "step": "0.01", "required": True},
            {"name": "Status", "label": "Status", "type": "select",
             "options": ["Available", "In Use", "Maintenance"], "required": True},
        ],
        "search_fields": ["RegistrationNumber"],
        "filter_fields": ["Status"],
    },

    "recyclingcenter": {
        "table": "recyclingcenter",
        "pk": "CenterID",
        "label": "Recycling Centers",
        "singular": "Recycling Center",
        "label_fields": ["CenterName"],
        "columns": [
            {"name": "CenterName", "label": "Center Name", "type": "text", "required": True},
            {"name": "Address", "label": "Address", "type": "text", "required": True},
            {"name": "PhoneNumber", "label": "Phone", "type": "text", "required": False},
            {"name": "OperatingHours", "label": "Operating Hours", "type": "text", "required": False},
        ],
        "search_fields": ["CenterName", "Address"],
        "filter_fields": [],
    },

    "collectionroute": {
        "table": "collectionroute",
        "pk": "RouteID",
        "label": "Collection Routes",
        "singular": "Route",
        "label_fields": ["RouteName"],
        "columns": [
            {"name": "RouteName", "label": "Route Name", "type": "text", "required": True},
            {"name": "AreaCovered", "label": "Area Covered", "type": "text", "required": True},
            {"name": "CollectionDay", "label": "Collection Day", "type": "select",
             "options": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
             "required": True},
            {"name": "CenterID", "label": "Recycling Center", "type": "fk",
             "fk_entity": "recyclingcenter", "required": True},
        ],
        "search_fields": ["RouteName", "AreaCovered"],
        "filter_fields": ["CollectionDay", "CenterID"],
    },

    "household": {
        "table": "household",
        "pk": "HouseholdID",
        "label": "Households",
        "singular": "Household",
        "label_fields": ["HouseholdName"],
        "columns": [
            {"name": "HouseholdName", "label": "Household Name", "type": "text", "required": True},
            {"name": "Address", "label": "Address", "type": "text", "required": True},
            {"name": "PhoneNumber", "label": "Phone", "type": "text", "required": False},
            {"name": "NumberOfResidents", "label": "Number of Residents", "type": "number", "required": True},
            # NOTE: the actual column in MariaDB is "RouteId" (lowercase d),
            # not "RouteID" like every other table -- keep this exact.
            {"name": "RouteId", "label": "Collection Route", "type": "fk",
             "fk_entity": "collectionroute", "required": True},
        ],
        "search_fields": ["HouseholdName", "Address", "PhoneNumber"],
        "filter_fields": ["RouteId"],
    },

    "employee": {
        "table": "employee",
        "pk": "EmployeeID",
        "label": "Employees",
        "singular": "Employee",
        "label_fields": ["FirstName", "LastName"],
        "columns": [
            {"name": "FirstName", "label": "First Name", "type": "text", "required": True},
            {"name": "LastName", "label": "Last Name", "type": "text", "required": True},
            {"name": "PhoneNumber", "label": "Phone", "type": "text", "required": False},
            {"name": "Email", "label": "Email", "type": "text", "required": True},
            {"name": "Position", "label": "Position", "type": "select",
             "options": ["Driver", "Collector", "Supervisor", "Manager", "Dispatcher", "Mechanic"],
             "required": True},
            {"name": "HireDate", "label": "Hire Date", "type": "date", "required": True},
        ],
        "search_fields": ["FirstName", "LastName", "Email"],
        "filter_fields": ["Position"],
    },

    "employeeassignment": {
        "table": "employeeassignment",
        "pk": "AssignmentID",
        "label": "Employee Assignments",
        "singular": "Employee Assignment",
        "label_fields": ["AssignmentID"],
        "columns": [
            {"name": "EmployeeID", "label": "Employee", "type": "fk", "fk_entity": "employee", "required": True},
            {"name": "RouteID", "label": "Route", "type": "fk", "fk_entity": "collectionroute", "required": True},
            {"name": "AssignmentDate", "label": "Assignment Date", "type": "date", "required": True},
        ],
        "search_fields": [],
        "filter_fields": ["EmployeeID", "RouteID"],
    },

    "routeassignment": {
        "table": "routeassignment",
        "pk": "RouteAssignmentID",
        "label": "Truck Route Assignments",
        "singular": "Route Assignment",
        "label_fields": ["RouteAssignmentID"],
        "columns": [
            {"name": "TruckID", "label": "Truck", "type": "fk", "fk_entity": "truck", "required": True},
            {"name": "RouteID", "label": "Route", "type": "fk", "fk_entity": "collectionroute", "required": True},
            {"name": "AssignmentDate", "label": "Assignment Date", "type": "date", "required": True},
        ],
        "search_fields": [],
        "filter_fields": ["TruckID", "RouteID"],
    },

    "recyclingdelivery": {
        "table": "recyclingdelivery",
        "pk": "DeliveryID",
        "label": "Recycling Deliveries",
        "singular": "Delivery",
        "label_fields": ["DeliveryID"],
        "columns": [
            {"name": "TruckID", "label": "Truck", "type": "fk", "fk_entity": "truck", "required": True},
            {"name": "CenterID", "label": "Recycling Center", "type": "fk",
             "fk_entity": "recyclingcenter", "required": True},
            {"name": "DeliveryDate", "label": "Delivery Date", "type": "date", "required": True},
            {"name": "WasteWeight", "label": "Waste Weight (kg)", "type": "number", "step": "0.01", "required": True},
        ],
        "search_fields": [],
        "filter_fields": ["TruckID", "CenterID"],
    },

    "complaint": {
        "table": "complaint",
        "pk": "ComplaintID",
        "label": "Complaints",
        "singular": "Complaint",
        "label_fields": ["ComplaintID"],
        "columns": [
            {"name": "HouseholdID", "label": "Household", "type": "fk", "fk_entity": "household", "required": True},
            {"name": "ComplaintDate", "label": "Complaint Date", "type": "date", "required": True},
            {"name": "ComplaintType", "label": "Complaint Type", "type": "select",
             "options": ["Missed Collection", "Damaged Bin", "Late Collection",
             "Spill Incident", "Behavioral", "Property Damage", "Other"],
             "required": True},
            {"name": "Description", "label": "Description", "type": "textarea", "required": True},
            {"name": "Status", "label": "Status", "type": "select",
             "options": ["Pending", "In Progress", "Resolved"], "required": True},
        ],
        "search_fields": ["Description"],
        "filter_fields": ["Status", "ComplaintType", "HouseholdID"],
    },
}