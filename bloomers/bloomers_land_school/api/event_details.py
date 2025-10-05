# Copyright (c) 2024, Bloomers Land School and contributors
# For license information, please see license.txt

import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def get_event_details(event_id):
    """Get detailed information about a specific event"""
    try:
        event = frappe.get_doc("Bloomers Events", event_id)
        
        if not event.published:
            return {"error": "Event not found or not published"}
        
        # Get event images if any
        event_images = []
        if event.events_images:
            for img in event.events_images:
                event_images.append({
                    "image": img.image,
                    "caption": img.caption,
                    "sequence_no": img.sequence_no
                })
        
        event_data = {
            "name": event.name,
            "title": event.title,
            "description": event.description,
            "featured_image": event.featured_image,
            "published": event.published,
            "creation": event.creation,
            "modified": event.modified,
            "event_images": event_images
        }
        
        return {"message": event_data}
        
    except frappe.DoesNotExistError:
        return {"error": "Event not found"}
    except Exception as e:
        frappe.log_error(f"Error getting event details: {str(e)}")
        return {"error": "An error occurred while fetching event details"}

