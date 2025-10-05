import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def get_recent_events():
    """Get recent published events"""
    try:
        # Check if doctype exists
        if not frappe.db.exists("DocType", "Bloomers Events"):
            return []
            
        events = frappe.get_all(
            "Bloomers Events",
            filters={"published": 1},
            fields=["name", "title", "description", "featured_image", "creation"],
            order_by="creation desc",
            limit=6
        )
        
        # Clean up description HTML for display
        for event in events:
            if event.description:
                # Remove HTML tags for clean display
                import re
                event.description = re.sub(r'<[^>]+>', '', event.description)
                # Limit description length
                if len(event.description) > 120:
                    event.description = event.description[:120] + "..."
        
        return events
    except Exception as e:
        frappe.log_error(f"Error fetching events: {str(e)}")
        return []

@frappe.whitelist(allow_guest=True)
def get_recent_videos():
    """Get recent published videos"""
    try:
        # Check if doctype exists
        if not frappe.db.exists("DocType", "Bloomers Videos"):
            return []
            
        videos = frappe.get_all(
            "Bloomers Videos",
            filters={"published": 1},
            fields=["name", "title", "description", "youtube_url", "thumbnail_image", "category", "duration", "featured", "creation"],
            order_by="creation desc",
            limit=6
        )
        
        # Clean up description HTML for display
        for video in videos:
            if video.description:
                # Remove HTML tags for clean display
                import re
                video.description = re.sub(r'<[^>]+>', '', video.description)
                # Limit description length
                if len(video.description) > 120:
                    video.description = video.description[:120] + "..."
        
        return videos
    except Exception as e:
        frappe.log_error(f"Error fetching videos: {str(e)}")
        return []

@frappe.whitelist(allow_guest=True)
def test_api():
    """Test API endpoint"""
    return {"status": "success", "message": "API is working"}
