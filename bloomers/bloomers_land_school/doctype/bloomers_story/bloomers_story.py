# Copyright (c) 2023, Bloomers and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class BloomersStory(Document):
    def validate(self):
        # Ensure keywords are lowercase and properly formatted
        if self.keywords:
            keywords = [k.strip().lower() for k in self.keywords.split(',')]
            self.keywords = ', '.join(keywords) 