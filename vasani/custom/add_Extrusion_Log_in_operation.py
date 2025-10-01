# /home/dell/Desktop/Abhishek/frappe-bench/apps/vasani/vasani/custom/add_Extrusion_Log_in_operation.py

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def add_extrusion_log_field():
    """
    Add 'Extrusion Log' Link field in Operation doctype
    """
    field_name = "extrusion_log"
    doctype = "Operation"

    # check if field already exists
    if not frappe.db.exists("Custom Field", {"dt": doctype, "fieldname": field_name}):
        create_custom_field(doctype, {
            "fieldname":"Extrusion Log" ,
            "label": "Extrusion Log",
            "fieldtype": "Link",
            "options": "Extrusion Log",  # custom doctype name
            "insert_after": "cutting_log",  # insert after specific field in Operation
            "reqd": 0,
        })
        frappe.msgprint("Extrusion Log field created in Operation doctype.")
    else:
        frappe.msgprint("Extrusion Log field already exists in Operation doctype.")
