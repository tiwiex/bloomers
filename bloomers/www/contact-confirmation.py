import frappe

def get_context(context):
    """
    Context for the contact confirmation page.
    """
    context.no_cache = 1
    context.show_sidebar = False
    
    return context


