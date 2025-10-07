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
        
        # Prepare email content for school staff
        email_subject = "📬 New Contact Form: {0}".format(subject)
        email_message = """
        <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9; border-radius: 10px;">
            <h2 style="color: #FF6F61; text-align: center;">🎯 New Contact Form Submission!</h2>
            
            <div style="background-color: white; padding: 20px; border-radius: 8px; margin: 20px 0;">
                <h3 style="color: #2E7D32; margin-top: 0; border-bottom: 2px solid #4CAF50; padding-bottom: 10px;">👤 Contact Details</h3>
                <table style="width: 100%; border-collapse: collapse;">
                    <tr>
                        <td style="padding: 10px 0; border-bottom: 1px solid #eee;">
                            <strong style="color: #555;">Name:</strong>
                        </td>
                        <td style="padding: 10px 0; border-bottom: 1px solid #eee;">
                            <span style="color: #333;">{0}</span>
                        </td>
                    </tr>
                    <tr>
                        <td style="padding: 10px 0; border-bottom: 1px solid #eee;">
                            <strong style="color: #555;">Email:</strong>
                        </td>
                        <td style="padding: 10px 0; border-bottom: 1px solid #eee;">
                            <a href="mailto:{1}" style="color: #1976D2; text-decoration: none;">{1}</a>
                        </td>
                    </tr>
                    <tr>
                        <td style="padding: 10px 0;">
                            <strong style="color: #555;">Subject:</strong>
                        </td>
                        <td style="padding: 10px 0;">
                            <span style="color: #333;">{2}</span>
                        </td>
                    </tr>
                </table>
            </div>
            
            <div style="background-color: white; padding: 20px; border-radius: 8px; margin: 20px 0;">
                <h3 style="color: #2E7D32; margin-top: 0; border-bottom: 2px solid #4CAF50; padding-bottom: 10px;">💬 Message</h3>
                <div style="background-color: #E8F5E9; padding: 15px; border-radius: 5px; border-left: 4px solid #4CAF50;">
                    <p style="font-size: 15px; line-height: 1.8; color: #333; margin: 0; white-space: pre-wrap;">{3}</p>
                </div>
            </div>
            
            <div style="text-align: center; padding: 20px; background-color: #FFF9C4; border-radius: 8px; margin: 20px 0; border-left: 4px solid #FFC107;">
                <p style="margin: 0; font-size: 16px; color: #F57F17; line-height: 1.6;">
                    <strong>⏰ Action Required:</strong><br>
                    Please respond within <strong>1-2 business days</strong> to keep parents & students happy! 😊<br>
                    <small style="color: #666; font-style: italic;">Quick replies = Happy families = Growing school! 🎉</small>
                </p>
            </div>
            
            <div style="background-color: white; padding: 15px; border-radius: 8px; margin: 20px 0; text-align: center;">
                <p style="margin: 5px 0; font-size: 14px; color: #666;">
                    <strong>Quick Actions:</strong>
                </p>
                <a href="mailto:{1}?subject=Re: {2}" style="display: inline-block; margin: 10px 5px; padding: 10px 20px; background-color: #4CAF50; color: white; text-decoration: none; border-radius: 5px; font-weight: bold;">
                    📧 Reply Now
                </a>
            </div>
            
            <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
            
            <div style="text-align: center; color: #666; font-size: 12px;">
                <p style="margin: 5px 0;"><strong>The Bloomersland School</strong></p>
                <p style="margin: 5px 0;">📧 This message was sent from the Bloomersland School contact form</p>
                <p style="margin: 5px 0;">🕐 Received at: {4}</p>
                <p style="margin: 15px 0 5px 0; font-size: 11px; font-style: italic; color: #999;">
                    💡 Tip: Set up email templates for common inquiries to respond even faster!
                </p>
            </div>
        </div>
        """.format(name, email, subject, message, frappe.utils.now_datetime().strftime("%Y-%m-%d %I:%M %p"))
        
        # Send email to school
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
        
        # Send confirmation email to the submitter
        confirmation_subject = "We Got Your Message! 🎉 - Bloomersland School"
        confirmation_message = """
        <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9; border-radius: 10px;">
            <h2 style="color: #FF6F61; text-align: center;">🎈 Message Received! 🎈</h2>
            
            <div style="background-color: white; padding: 20px; border-radius: 8px; margin: 20px 0;">
                <p style="font-size: 16px; color: #333;">Hi <strong>{0}</strong>,</p>
                
                <p style="font-size: 16px; color: #333; line-height: 1.6;">
                    Thank you for reaching out to Bloomersland School! We've received your message and our team is already on it 
                    (probably faster than a kid spotting a cookie jar from across the room! 🍪).
                </p>
                
                <div style="background-color: #E8F5E9; padding: 15px; border-radius: 5px; margin: 20px 0; border-left: 4px solid #4CAF50;">
                    <h3 style="color: #2E7D32; margin-top: 0;">📝 Your Message Summary:</h3>
                    <p style="margin: 5px 0;"><strong>Subject:</strong> {1}</p>
                    <p style="margin: 5px 0;"><strong>Message:</strong> {2}</p>
                </div>
                
                <p style="font-size: 16px; color: #333; line-height: 1.6;">
                    We'll get back to you <strong>within 1-2 business days</strong> (which is still faster than getting a toddler 
                    ready for school in the morning! ⏰).
                </p>
                
                <p style="font-size: 16px; color: #333; line-height: 1.6;">
                    In the meantime, feel free to explore our website or give us a call if you need immediate assistance.
                </p>
                
                <div style="text-align: center; margin: 30px 0;">
                    <p style="font-size: 48px; margin: 10px 0;">🚀</p>
                    <p style="font-size: 14px; color: #666; font-style: italic;">
                        "Education is not the filling of a pail, but the lighting of a fire." <br/>
                        - And we've got plenty of sparklers! ✨
                    </p>
                </div>
                
                <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                
                <div style="text-align: center; color: #666; font-size: 14px;">
                    <p style="margin: 5px 0;"><strong>The Bloomersland School</strong></p>
                    <p style="margin: 5px 0;">📍 20 Ojo Oyewo Rd, Eti-Osa, Lagos Nigeria</p>
                    <p style="margin: 5px 0;">📞 +234 818 622 8261 | +234 818 622 8262</p>
                    <p style="margin: 5px 0;">📧 info@bloomersland.com.ng</p>
                    <p style="margin: 15px 0 5px 0; font-size: 12px; font-style: italic;">
                        P.S. If you didn't send this message, someone might be playing a prank. 
                        Please let us know and we'll investigate (Detective Badge: 🕵️)
                    </p>
                </div>
            </div>
        </div>
        """.format(name, subject, message[:200] + "..." if len(message) > 200 else message)
        
        try:
            frappe.sendmail(
                recipients=[email],
                sender=from_email,
                subject=confirmation_subject,
                message=confirmation_message,
                delayed=False
            )
            frappe.logger().info("Confirmation email sent to {}".format(email))
        except Exception as conf_error:
            frappe.logger().error("Failed to send confirmation email: {}".format(str(conf_error)))
            # Don't fail the whole operation if confirmation email fails
        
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

