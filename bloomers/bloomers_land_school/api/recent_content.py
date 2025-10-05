# Copyright (c) 2024, Bloomers Land School and contributors
# For license information, please see license.txt

import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def get_recent_events():
    """Get recent published events"""
    try:
        events = frappe.get_all("Bloomers Events", 
                               filters={"published": 1}, 
                               fields=["name", "title", "description", "featured_image"], 
                               order_by="creation desc", 
                               limit=6)
        
        return {"message": events}
        
    except Exception as e:
        frappe.log_error(f"Error getting recent events: {str(e)}")
        return {"error": "An error occurred while fetching events"}

@frappe.whitelist(allow_guest=True)
def get_recent_videos():
    """Get recent published videos"""
    try:
        videos = frappe.get_all("Bloomers Videos", 
                               filters={"published": 1}, 
                               fields=["name", "title", "description", "youtube_url", "thumbnail_image", "category", "duration", "featured"], 
                               order_by="creation desc", 
                               limit=6)
        
        return {"message": videos}
        
    except Exception as e:
        frappe.log_error(f"Error getting recent videos: {str(e)}")
        return {"error": "An error occurred while fetching videos"}

