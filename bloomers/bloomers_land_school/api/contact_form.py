import frappe
from frappe import _


@frappe.whitelist(allow_guest=True, methods=['POST'])
def submit_contact_form(name=None, email=None, subject=None, message=None):
    """
    Handle contact form submission from the website.
    Sends email to configured recipients using settings from Bloomers Settings.
    
    Args:
        name: Name of the person submitting the form
        email: Email address of the person submitting the form
        subject: Subject of the message
        message: Message content
    
    Returns:
        dict: Success status and message
    """
    try:
        # Log the incoming parameters for debugging
        frappe.logger().info("=" * 80)
        frappe.logger().info("CONTACT FORM SUBMISSION RECEIVED")
        frappe.logger().info("Parameters received:")
        frappe.logger().info("  Name: {}".format(name))
        frappe.logger().info("  Email: {}".format(email))
        frappe.logger().info("  Subject: {}".format(subject))
        frappe.logger().info("  Message: {}".format(message))
        
        # Validate required fields
        if not name or not email or not subject or not message:
            missing_fields = []
            if not name:
                missing_fields.append("name")
            if not email:
                missing_fields.append("email")
            if not subject:
                missing_fields.append("subject")
            if not message:
                missing_fields.append("message")
            
            error_msg = _("Missing required fields: {0}").format(", ".join(missing_fields))
            frappe.logger().error(f"Contact form validation error: {error_msg}")
            
            return {
                "success": False,
                "message": _("All fields are required. Please fill in all fields.")
            }
        
        # Validate email format
        import re
        email_pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
        if not re.match(email_pattern, email):
            frappe.logger().error(f"Invalid email format: {email}")
            return {
                "success": False,
                "message": _("Please provide a valid email address.")
            }
        
        # Get Bloomers Settings
        try:
            settings = frappe.get_single("Bloomers Settings")
        except Exception as e:
            frappe.logger().error("Error fetching Bloomers Settings: {}".format(str(e)))
            settings = None
        
        # Get from email (default to info@bloomersland.com.ng if not set)
        from_email = "info@bloomersland.com.ng"
        if settings and settings.get("contact_from_email"):
            from_email = settings.contact_from_email
        
        frappe.logger().info("Email Configuration:")
        frappe.logger().info("  From Email: {}".format(from_email))
        
        # Get CC emails if configured
        cc_emails = []
        if settings and settings.get("contact_cc_emails"):
            # Split by comma and strip whitespace
            cc_emails = [e.strip() for e in settings.contact_cc_emails.split(",") if e.strip()]
        
        frappe.logger().info("  CC Emails: {}".format(cc_emails if cc_emails else "None"))
        
        # Prepare email content
        email_subject = "Contact Form: {0}".format(subject)
        email_message = """
        <h3>New Contact Form Submission</h3>
        <p><strong>Name:</strong> {0}</p>
        <p><strong>Email:</strong> {1}</p>
        <p><strong>Subject:</strong> {2}</p>
        <hr>
        <p><strong>Message:</strong></p>
        <p>{3}</p>
        <hr>
        <p><small>This message was sent from the Bloomersland School contact form.</small></p>
        """.format(name, email, subject, message)
        
        # Send email
        frappe.logger().info("Attempting to send email...")
        frappe.logger().info("  Recipients: {}".format([from_email]))
        frappe.logger().info("  CC: {}".format(cc_emails if cc_emails else "None"))
        frappe.logger().info("  Sender: {}".format(from_email))
        frappe.logger().info("  Reply-To: {}".format(email))
        frappe.logger().info("  Subject: {}".format(email_subject))
        
        frappe.sendmail(
            recipients=[from_email],
            cc=cc_emails if cc_emails else None,
            sender=from_email,
            subject=email_subject,
            message=email_message,
            reply_to=email,
            delayed=False
        )
        
        # Log the successful submission
        frappe.logger().info("Contact form submitted successfully by {} ({})".format(name, email))
        frappe.logger().info("=" * 80)
        
        return {
            "success": True,
            "message": _("Thank you for contacting us! We will get back to you soon.")
        }
        
    except Exception as e:
        error_msg = str(e)
        frappe.log_error(frappe.get_traceback(), "Contact Form Submission Error")
        frappe.logger().error("CONTACT FORM ERROR: {}".format(error_msg))
        frappe.logger().error(frappe.get_traceback())
        frappe.logger().info("=" * 80)
        
        return {
            "success": False,
            "message": _("There was an error submitting your message. Please try again or contact us directly via email.")
        }

