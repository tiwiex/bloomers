import frappe
from frappe.model.document import Document

class BloomersPhotoGallery(Document):
    def validate(self):
        # Add any validation logic here
        pass

    def before_save(self):
        # Any logic to run before saving the document
        pass

    def after_insert(self):
        # Logic to run after a new document is inserted
        pass
