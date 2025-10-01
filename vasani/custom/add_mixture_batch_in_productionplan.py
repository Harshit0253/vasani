import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field

def add_mixture_batch_field_in_productionplan():
    # check if field already exists
    if not frappe.db.exists("Custom Field", "Production Plan-mixture_batch"):
        create_custom_field(
            "Production Plan",
            {
                "fieldname": "mixture_batch",
                "label": "Mixture Batch",
                "fieldtype": "Link",   # તમે Data, Link, Table કંઈપણ રાખી શકો છો
                "options": "Mixture Batch",  # Link field હોય તો target doctype લખવું
                "insert_after": "get_items_from",   # field ક્યાં બતાવવું છે (તમે બદલી શકો છો)
                "reqd": 0
            }
        )
