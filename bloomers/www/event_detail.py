import frappe
from frappe import _


def _get_event_by_name_or_route(identifier: str):
    """Try to fetch a Bloomers Event by name first, then by route with fallbacks.

    Supports identifiers like:
    - Exact document name (e.g., "EVENT-0026")
    - Website route (e.g., "bloomers-events/EVENT-0026" or "EVENT-0026") if a route field exists
    """
    if not identifier:
        return None

    # Try by exact name first
    if frappe.db.exists("Bloomers Events", identifier):
        return frappe.get_doc("Bloomers Events", identifier)

    # Try by route if the Doctype has a route field
    try:
        columns = set(frappe.db.get_table_columns("Bloomers Events") or [])
    except Exception:
        columns = set()

    if "route" in columns:
        # Direct route match
        event = frappe.get_all(
            "Bloomers Events",
            filters={"route": identifier, "published": 1},
            fields=["name"],
            limit=1,
        )
        if event:
            return frappe.get_doc("Bloomers Events", event[0].name)

        # Try with 'bloomers-events/' prefix
        if not identifier.startswith("bloomers-events/"):
            event = frappe.get_all(
                "Bloomers Events",
                filters={"route": f"bloomers-events/{identifier}", "published": 1},
                fields=["name"],
                limit=1,
            )
            if event:
                return frappe.get_doc("Bloomers Events", event[0].name)

        # Try without 'bloomers-events/' prefix
        if identifier.startswith("bloomers-events/"):
            stripped = identifier.split("/", 1)[1]
            event = frappe.get_all(
                "Bloomers Events",
                filters={"route": stripped, "published": 1},
                fields=["name"],
                limit=1,
            )
            if event:
                return frappe.get_doc("Bloomers Events", event[0].name)

    return None


def get_context(context):
    """Build context for event details page.

    Accepts:
    - Path parameter: name (from route /event_detail/<name> and aliases)
    - Query parameters: event or event_route (e.g., /event_detail?event=<route_or_name>)
    """
    identifier = (
        frappe.form_dict.get("event")
        or frappe.form_dict.get("event_route")
        or frappe.form_dict.get("name")
    )

    # Debug log to trace routing/params in case of issues
    try:
        frappe.log_error(
            message=f"Event Details Debug: form_dict={dict(frappe.form_dict)}, identifier={identifier}",
            title="Event Details Routing"
        )
    except Exception:
        pass

    if not identifier:
        frappe.throw(_("Event not found"), frappe.PageNotFoundError)

    try:
        event = _get_event_by_name_or_route(identifier)
        if not event:
            if frappe.db.exists("Bloomers Events", identifier):
                event = frappe.get_doc("Bloomers Events", identifier)
            else:
                frappe.throw(_("Event not found"), frappe.PageNotFoundError)

        # Ensure published
        if not getattr(event, "published", 0):
            frappe.throw(_("Event not found"), frappe.PageNotFoundError)

        # Get event images from photo gallery
        event_images = []
        try:
            # Fetch images from photo gallery where is_event_image=1 and event=current event
            gallery_images = frappe.get_all(
                "Bloomers Photo Gallery",
                filters={
                    "is_event_image": 1,
                    "event": event.name,
                    "published": 1
                },
                fields=["name", "image", "title", "description"],
                order_by="creation desc"
            )
            
            for img in gallery_images:
                event_images.append({
                    "image": img.image,
                    "caption": img.title or img.description or "",
                    "sequence_no": 0  # We'll use creation order for now
                })
        except Exception as e:
            frappe.log_error(f"Error fetching event images from photo gallery: {str(e)}")
            event_images = []

        # Debug logging for image issues
        try:
            frappe.log_error(
                message=f"Event {event.name} - Featured Image: {getattr(event, 'featured_image', 'None')}, Event Images Count: {len(event_images)}, Event Images: {event_images}",
                title="Event Images Debug"
            )
        except Exception:
            pass

        # Add event and related data to context
        context.event = event
        context.event_images = event_images
        context.title = event.title
        context.meta_description = (
            event.description[:160] if getattr(event, "description", None) else f"Details about {event.title}"
        )
        # Ensure featured_image is available in the template
        if hasattr(event, 'featured_image') and event.featured_image:
            context.featured_image = event.featured_image
    except frappe.PageNotFoundError:
        raise
    except Exception as e:
        frappe.log_error(f"Error getting event detail context: {str(e)}")
        frappe.throw(_("Error loading event"), frappe.PageNotFoundError)

    return context
