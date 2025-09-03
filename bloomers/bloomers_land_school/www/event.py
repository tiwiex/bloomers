import frappe
from frappe import _

def get_context(context):
    """Get context for individual event page"""
    event_name = frappe.form_dict.name
    
    if not event_name:
        frappe.throw(_("Event not found"), frappe.PageNotFoundError)
    
    if not frappe.db.exists("Bloomers Events", event_name):
        frappe.throw(_("Event not found"), frappe.PageNotFoundError)
    
    try:
        event = frappe.get_doc("Bloomers Events", event_name)
        
        # Check if event is published
        if not event.published:
            frappe.throw(_("Event not found"), frappe.PageNotFoundError)
        
        # Get event images from the child table
        event_images = frappe.get_all(
            "Bloomers Event Images",
            filters={"parent": event_name},
            fields=["image", "caption", "sequence_no"],
            order_by="sequence_no asc"
        )
        
        context.event = event
        context.event.events_images = event_images
        context.title = event.title
        context.meta_description = event.description[:160] if event.description else f"Details about {event.title}"
        
    except Exception as e:
        frappe.log_error(f"Error getting event context: {str(e)}")
        frappe.throw(_("Error loading event"), frappe.PageNotFoundError)
    
    return context
