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