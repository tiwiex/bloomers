import frappe
from frappe.model.document import Document


class BloomersPhotoGallery(Document):
    def validate(self):
        """Validate photo gallery data"""
        # If this is an event image, ensure event is selected
        if self.is_event_image and not self.event:
            frappe.throw("Event must be selected when 'Is Event Image' is checked")
        
        # If this is not an event image, clear the event field
        if not self.is_event_image:
            self.event = None

    def before_save(self):
        """Logic to run before saving the document"""
        pass

    def after_insert(self):
        """Logic to run after a new document is inserted"""
        pass


