import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def add_socketing_threading_log_field():
    """
    Add 'Socketing Threading Log' field in Operation doctype
    """
    if not frappe.db.exists("Custom Field", "Operation-socketing_threading_log"):
        create_custom_field(
            "Operation",
            {
                "fieldname": "socketing_threading_log",
                "label": "Socketing Threading Log",
                "fieldtype": "Link",   # change to Table, Data, or Text if needed
                "options": "Socketing Threading Log",  # doctype name if Link or Table
                "insert_after": "cutting_log",  # field position (optional - adjust as per UI)
            }
        )