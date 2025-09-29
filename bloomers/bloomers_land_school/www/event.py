import frappe
from frappe import _


def _get_event_by_name_or_route(identifier: str):
    """Try to fetch a Bloomers Event by name first, then by route with fallbacks.

    Supports identifiers like:
    - Exact document name (e.g., "EVENT-0026")
    - Website route (e.g., "bloomers-events/EVENT-0026" or "EVENT-0026") if a route field exists
    """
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
    """Get context for individual event page.

    Accepts:
    - Path parameter: name (from route /event/<name>)
    - Query parameters: event or event_route (e.g., /event?event=<route_or_name>)
    """
    # Prefer explicit query params; fallback to route param
    identifier = (
        frappe.form_dict.get("event")
        or frappe.form_dict.get("event_route")
        or frappe.form_dict.get("name")
    )

    if not identifier:
        frappe.throw(_("Event not found"), frappe.PageNotFoundError)

    try:
        event = _get_event_by_name_or_route(identifier)
        if not event:
            # Final fallback: try by name with published filter
            if frappe.db.exists("Bloomers Events", identifier):
                event = frappe.get_doc("Bloomers Events", identifier)
            else:
                frappe.throw(_("Event not found"), frappe.PageNotFoundError)

        # Check if event is published
        if not getattr(event, "published", 0):
            frappe.throw(_("Event not found"), frappe.PageNotFoundError)

        # Get event images from the child table
        event_images = frappe.get_all(
            "Bloomers Event Images",
            filters={"parent": event.name},
            fields=["image", "caption", "sequence_no"],
            order_by="sequence_no asc",
        )

        context.event = event
        context.event.events_images = event_images
        context.title = event.title
        context.meta_description = (
            event.description[:160] if getattr(event, "description", None) else f"Details about {event.title}"
        )

    except frappe.PageNotFoundError:
        raise
    except Exception as e:
        frappe.log_error(f"Error getting event context: {str(e)}")
        frappe.throw(_("Error loading event"), frappe.PageNotFoundError)

    return context
