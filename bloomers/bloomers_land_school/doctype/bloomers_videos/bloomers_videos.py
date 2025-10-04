# Copyright (c) 2024, Bloomers Land School and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
import re

class BloomersVideos(Document):
    def validate(self):
        """Validate the YouTube URL format"""
        if self.youtube_url:
            self.youtube_url = self.clean_youtube_url(self.youtube_url)
    
    def clean_youtube_url(self, url):
        """Extract and clean YouTube URL to standard format"""
        # Extract video ID from various YouTube URL formats
        patterns = [
            r'(?:https?://)?(?:www\.)?youtube\.com/watch\?v=([a-zA-Z0-9_-]+)',
            r'(?:https?://)?(?:www\.)?youtu\.be/([a-zA-Z0-9_-]+)',
            r'(?:https?://)?(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                video_id = match.group(1)
                return f"https://www.youtube.com/watch?v={video_id}"
        
        # If no pattern matches, return original URL
        return url
    
    def get_youtube_embed_url(self):
        """Get YouTube embed URL for iframe"""
        if self.youtube_url:
            video_id = self.extract_video_id()
            if video_id:
                return f"https://www.youtube.com/embed/{video_id}"
        return None
    
    def get_youtube_thumbnail_url(self):
        """Get YouTube thumbnail URL"""
        if self.youtube_url:
            video_id = self.extract_video_id()
            if video_id:
                return f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg"
        return None
    
    def extract_video_id(self):
        """Extract video ID from YouTube URL"""
        patterns = [
            r'(?:https?://)?(?:www\.)?youtube\.com/watch\?v=([a-zA-Z0-9_-]+)',
            r'(?:https?://)?(?:www\.)?youtu\.be/([a-zA-Z0-9_-]+)',
            r'(?:https?://)?(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, self.youtube_url)
            if match:
                return match.group(1)
        return None

# Website configuration for the doctype
def get_website_generator_context(context, doc):
    """Get context for website generation"""
    context.no_cache = 1
    context.show_sidebar = 1
    context.parents = [
        {"name": "Home", "route": "/"},
        {"name": "Videos", "route": "/videos"}
    ]
