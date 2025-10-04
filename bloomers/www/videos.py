# Copyright (c) 2024, Bloomers Land School and contributors
# For license information, please see license.txt

import frappe

def get_context(context):
    """Get context for videos page"""
    context.title = "Videos - Bloomers Land School"
    context.metatags = {
        "description": "Watch our latest videos showcasing school activities, events, and educational content at Bloomers Land School.",
        "keywords": "school videos, educational videos, school activities, Bloomers Land School"
    }
