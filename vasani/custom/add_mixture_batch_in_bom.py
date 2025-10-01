import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def add_mixture_batch_field():
    # check if field already exists
    if not frappe.db.exists("Custom Field", "BOM-mixture_batch"):
        create_custom_field(
            "BOM",
            {
                "fieldname": "mixture_batch",
                "label": "Mixture Batch",
                "fieldtype": "Link",        # or Data / Table, depends on your use case
                "options": "Mixture Batch", # target doctype
                "insert_after": "item",     # existing field after which it will be added
                "reqd": 0,
            }
        )
        frappe.db.commit()
