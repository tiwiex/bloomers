import frappe
from frappe.model.document import Document

class Testimony(Document):
    def validate(self):
        self.validate_guardian()
        self.set_guardian_details()
    
    def validate_guardian(self):
        # Ensure student is linked to guardian
        if self.student:
            guardian_list = frappe.get_all(
                "Guardian Student", 
                filters={
                    "parent": self.guardian,
                    "student": self.student
                }
            )
            if not guardian_list:
                frappe.throw("Selected student is not linked to this guardian")
    
    def set_guardian_details(self):
        if self.guardian:
            guardian = frappe.get_doc("Guardian", self.guardian)
            if not self.guardian_image:
                self.guardian_image = guardian.image
            if not self.guardian_designation:
                self.guardian_designation = guardian.occupation
    
    def on_update(self):
        if self.status == "Approved" and not self.publish_date:
            self.db_set('publish_date', frappe.utils.today())