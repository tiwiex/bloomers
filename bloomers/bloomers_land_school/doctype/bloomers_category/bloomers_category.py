# Copyright (c) 2024, Bloomers Land School and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class BloomersCategory(Document):
	def validate(self):
		"""Validate category data"""
		if self.sort_order is None:
			self.sort_order = 0
		
		# Ensure category name is unique
		if frappe.db.exists("Bloomers Category", {"category_name": self.category_name, "name": ["!=", self.name]}):
			frappe.throw(f"Category '{self.category_name}' already exists")
	
	def on_update(self):
		"""Update cache when category is updated"""
		frappe.cache().delete_value("bloomers_categories")
	
	def on_trash(self):
		"""Check if category is being used before deletion"""
		# Check if category is used in videos
		video_count = frappe.db.count("Bloomers Videos", {"category": self.name})
		if video_count > 0:
			frappe.throw(f"Cannot delete category '{self.category_name}' as it is used in {video_count} video(s)")
		
		# Check if category is used in events
		event_count = frappe.db.count("Bloomers Events", {"category": self.name})
		if event_count > 0:
			frappe.throw(f"Cannot delete category '{self.category_name}' as it is used in {event_count} event(s)")
		
		# Clear cache
		frappe.cache().delete_value("bloomers_categories")


@frappe.whitelist()
def get_active_categories():
	"""Get all active categories for dropdowns"""
	cache_key = "bloomers_categories"
	categories = frappe.cache().get_value(cache_key)
	
	if not categories:
		categories = frappe.get_all(
			"Bloomers Category",
			filters={"is_active": 1},
			fields=["name", "category_name", "color", "sort_order"],
			order_by="sort_order, category_name"
		)
		frappe.cache().set_value(cache_key, categories)
	
	return categories


@frappe.whitelist()
def get_category_options():
	"""Get category options for form dropdowns"""
	categories = get_active_categories()
	return [{"value": cat.name, "label": cat.category_name} for cat in categories]
