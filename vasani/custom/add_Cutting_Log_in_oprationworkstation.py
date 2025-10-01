# /home/dell/Desktop/Abhishek/frappe-bench/apps/vasani/vasani/vasani/doctype/custom/add_Cutting_Log_in_oprationworkstation.py

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def add_cutting_log_field():
    """Add 'Cutting Log' field in Operation and Workstation doctypes"""

    # For Operation Doctype
    if not frappe.db.exists("Custom Field", "Operation-cutting_log"):
        create_custom_field(
            "Operation",
            {
                "fieldname": "cutting_log",
                "label": "Cutting Log",
                "fieldtype": "Link",       # Link → If you have a Cutting Log Doctype
                "options": "Cutting Log",  # Name of target Doctype
                "insert_after": "Workstation",  # adjust as per need
            }
        )

    # For Workstation Doctype
    if not frappe.db.exists("Custom Field", "Workstation-cutting_log"):
        create_custom_field(
            "Workstation",
            {
                "fieldname": "cutting_log",
                "label": "Cutting Log",
                "fieldtype": "Link",
                "options": "Cutting Log",
                "insert_after": "workstation_name",  # adjust as per need
            }
        )
