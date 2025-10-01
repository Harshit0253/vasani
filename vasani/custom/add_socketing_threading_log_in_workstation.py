# /home/dell/Desktop/Abhishek/frappe-bench/apps/vasani/vasani/vasani/doctype/custom/add_socketing_threading_log_in_workstation.py

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def add_socketing_threading_log_field():
    """
    Add 'Socketing Threading Log' field in Workstation doctype
    """

    if not frappe.db.exists("Custom Field", "Workstation-socketing_threading_log"):
        create_custom_field(
            "Workstation",
            {
                "fieldname": "socketing_threading_log",
                "label": "Socketing Threading Log",
                "fieldtype": "Link",      # athva Table / Data jo requirement hoy to
                "options": "Socketing Threading Log",  # Doctype name jya link karvu hoy
                "insert_after": "cutting_log",       # kyaa field pachi add karvu hoy to
            }
        )
