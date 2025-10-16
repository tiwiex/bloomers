# Copyright (c) 2025, Bloomers Land School and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import get_files_path
import os
from PIL import Image


class BloomersClasses(Document):
	def on_update(self):
		# Resize class image to 2560x1706 when updated
		if self.bloomers_class_image:
			self.resize_class_image()
	
	def resize_class_image(self):
		"""Resize the class image to 2560x1706 pixels"""
		try:
			# Get the file path
			file_path = get_files_path(self.bloomers_class_image)
			
			if os.path.exists(file_path):
				# Open and resize the image
				with Image.open(file_path) as img:
					# Convert to RGB if necessary (handles RGBA, P mode images)
					if img.mode in ('RGBA', 'P'):
						img = img.convert('RGB')
					
					# Resize to 2560x1706
					resized_img = img.resize((2560, 1706), Image.Resampling.LANCZOS)
					
					# Save the resized image
					resized_img.save(file_path, 'JPEG', quality=95, optimize=True)
					
					frappe.msgprint(f"Class image resized to 2560x1706 pixels")
		except Exception as e:
			frappe.log_error(f"Error resizing class image: {str(e)}", "Class Image Resize Error")
			frappe.msgprint(f"Error resizing image: {str(e)}", alert=True)
