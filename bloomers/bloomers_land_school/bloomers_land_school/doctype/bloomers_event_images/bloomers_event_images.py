import frappe
from frappe.model.document import Document

class BloomersEventImages(Document):
    def validate(self):
        # Add any validation logic here
        pass

# This function will be called when an image is attached
def attach_image(doc, method):
    if doc.attached_to_doctype == 'Bloomers Event Images' and doc.attached_to_name:
        # Update the image field in the child table
        frappe.db.set_value('Bloomers Event Images', doc.attached_to_name, 'image', doc.file_url)

# Connect the attach event to our function
def on_doctype_update():
    frappe.get_doc({
        'doctype': 'DocType',
        'name': 'File',
        'on_update': 'bloomers_land_school.bloomers_land_school.doctype.bloomers_event_images.bloomers_event_images.attach_image'
    }).save()
