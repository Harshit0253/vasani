import frappe
from frappe.model.document import Document
from frappe.utils import flt

def update_consumed_qty_for_required_items(self):
	"""
	Update consumed qty from submitted stock entries
	against a work order for each stock item
	"""

	for item in self.required_items:
		consumed_qty = frappe.db.sql(
			"""
			SELECT
				SUM(detail.qty)
			FROM
				`tabStock Entry` entry,
				`tabStock Entry Detail` detail
			WHERE
				entry.work_order = %(name)s
					AND (entry.purpose = "Material Consumption for Manufacture"
						OR entry.purpose = "Manufacture")
					AND entry.docstatus = 1
					AND detail.parent = entry.name
					AND detail.s_warehouse IS NOT null
					AND (detail.item_code = %(item)s
						OR detail.original_item = %(item)s)
			""",
			{"name": self.name, "item": item.item_code},
		)[0][0]

		item.db_set("consumed_qty", flt(consumed_qty), update_modified=False)

	# 🔹 Extra logic for compound_storage
	update_compound_storage(self)


def update_compound_storage(self):
	"""
	If master_batch is set and Work Order purpose is Manufacture,
	then auto update compound_storage field.
	"""
	if self.master_batch and self.produced_qty > 0:
		# Example: You can directly set compound_storage = master_batch
		self.db_set("compound_storage", self.master_batch, update_modified=False)
		frappe.msgprint(f"Compound Storage updated with Master Batch: {self.master_batch}")
