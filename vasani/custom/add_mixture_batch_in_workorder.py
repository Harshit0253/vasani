import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def add_mixture_batch_field_in_workorder():
    # check if field already exists
    if not frappe.db.exists("Custom Field", "Work Order-mixture_batch"):
        create_custom_field(
            "Work Order",
            {
                "fieldname": "mixture_batch",
                "label": "Mixture Batch",
                "fieldtype": "Link",          # Link to your Mixture Batch doctype
                "options": "Mixture Batch",   # target doctype
                "insert_after": "production_item",  # Work Order ma already hoto field
                "reqd": 0,
            }
        )
        frappe.db.commit()