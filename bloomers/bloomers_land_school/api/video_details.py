# Copyright (c) 2024, Bloomers Land School and contributors
# For license information, please see license.txt

import frappe
from frappe import _

@frappe.whitelist(allow_guest=True)
def get_video_details(video_id):
    """Get detailed information about a specific video"""
    try:
        video = frappe.get_doc("Bloomers Videos", video_id)
        
        if not video.published:
            return {"error": "Video not found or not published"}
        
        # Extract video ID from YouTube URL for thumbnail
        video_id_from_url = video.extract_video_id() if hasattr(video, 'extract_video_id') else None
        
        video_data = {
            "name": video.name,
            "title": video.title,
            "description": video.description,
            "youtube_url": video.youtube_url,
            "thumbnail_image": video.thumbnail_image,
            "category": video.category,
            "duration": video.duration,
            "featured": video.featured,
            "published": video.published,
            "video_tags": video.video_tags,
            "creation": video.creation,
            "modified": video.modified,
            "video_id": video_id_from_url
        }
        
        return {"message": video_data}
        
    except frappe.DoesNotExistError:
        return {"error": "Video not found"}
    except Exception as e:
        frappe.log_error(f"Error getting video details: {str(e)}")
        return {"error": "An error occurred while fetching video details"}

