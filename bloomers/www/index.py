import frappe

def get_context(context):
    context.sliders = frappe.get_all(
        "Bloomers Slider",
        filters={"is_active": 1},
        fields=[
            "title",
            "subtitle",
            "image",
            "primary_action_label",
            "primary_action_url",
            "secondary_action_label",
            "secondary_action_url"
        ],
        order_by="sequence_no"
    )
    
    # First, let's get all testimonies without filters to see if we have any
    all_testimonies = frappe.get_all(
        "Testimony",
        fields=[
            "name",
            "content",
            "guardian_image",
            "guardian",
            "guardian_designation",
            "rating",
            "title",
            "status",
            "publish_date"
        ]
    )
    
    frappe.logger().debug(f"All testimonies: {all_testimonies}")
    
    # Now get filtered testimonies
    context.testimonials = frappe.get_all(
        "Testimony",
        filters={
            "status": "Approved",
            "publish_date": ["<=", frappe.utils.today()]
        },
        fields=[
            "content",
            "guardian_image",
            "guardian",
            "guardian_designation",
            "rating",
            "title"
        ],
        order_by="publish_date desc",
        limit=6
    )
    
    frappe.logger().debug(f"Filtered testimonials: {context.testimonials}")
    
    # Get guardian names
    for testimony in context.testimonials:
        guardian = frappe.get_doc("Guardian", testimony.guardian)
        testimony.guardian_name = guardian.get("guardian_name", guardian.name)

    return context
