# Copyright (c) 2024, Taiwo Akinosho and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class BloomersEvents(Document):
    pass

# Website configuration for the doctype
def get_website_generator_context(context, doc):
    """Get context for website generation"""
    context.update({
        "title": doc.title,
        "description": doc.description,
        "featured_image": doc.featured_image,
        # Provide the full document as `event` for templates expecting this key
        "event": doc
    })
    return context

# Set website attributes
BloomersEvents.website = type('obj', (object,), {
    'condition_field': 'published',
    'page_title_field': 'title',
    'template': 'templates/event_detail.html',
    'no_cache': 1,
    'no_sitemap': 0,
    'sitemap_priority': 0.5
})
