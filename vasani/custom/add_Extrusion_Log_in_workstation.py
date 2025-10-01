# /home/dell/Desktop/Abhishek/frappe-bench/apps/vasani/vasani/custom/add_Extrusion_Log_in_workstation.py

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def add_extrusion_log_field():
    """Add Extrusion Log link field in Workstation doctype"""
    field = {
        "fieldname": "extrusion_log",
        "label": "Extrusion Log",
        "fieldtype": "Link",
        "options": "Extrusion Log",   # doctype name
        "insert_after": "cutting_log",  # field position
    }

    create_custom_field("Workstation", field)
    frappe.db.commit()
