import frappe

def get_bloomers_settings():
    """Get Bloomers Settings with decrypted API key"""
    settings = frappe.get_single("Bloomers Settings")
    return settings