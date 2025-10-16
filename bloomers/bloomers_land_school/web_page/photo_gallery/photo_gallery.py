from frappe import _

def get_context(context):
    context.title = _("Photo Gallery")
    context.breadcrumbs = [
        {"label": _("Home"), "route": "/"},
        {"label": _("Gallery"), "route": "/gallery"},
        {"label": _("Photo Gallery"), "route": "/photo-gallery"}
    ]
    
    # Get all published gallery images (excluding event images)
    context.gallery_images = frappe.get_all(
        'Bloomers Photo Gallery',
        fields=['name', 'image', 'title', 'category', 'description'],
        filters={'published': 1, 'is_event_image': 0},
        order_by='creation desc'
    )
    
    # Get unique categories for filtering
    context.categories = list({img.category for img in context.gallery_images if img.category})
