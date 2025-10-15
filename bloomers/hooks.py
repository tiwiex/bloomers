app_name = "bloomers"
app_title = "Bloomers Land School"
app_publisher = "Taiwo Akinosho"
app_description = "Bloomers Land School"
app_email = "tiwiex@yahoo.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "bloomers",
# 		"logo": "/assets/bloomers/logo.png",
# 		"title": "Bloomers Land School",
# 		"route": "/bloomers",
# 		"has_permission": "bloomers.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/bloomers/css/bloomers.css"
# app_include_js = "/assets/bloomers/js/bloomers.js"

# include js, css files in header of web template
# web_include_css = "/assets/bloomers/css/bloomers.css"
# web_include_js = "/assets/bloomers/js/bloomers.js"

# Website Route Rules
# -------------------
website_route_rules = [
    {"from_route": "/event_detail", "to_route": "event_detail"},
    {"from_route": "/event_detail/<name>", "to_route": "event_detail"},
    # Aliases to avoid breaking old links
    {"from_route": "/event_details/<name>", "to_route": "event_detail"},
    {"from_route": "/events/<name>", "to_route": "event_detail"},
    {"from_route": "/event/<name>", "to_route": "event_detail"},
    {"from_route": "/bloomers-events/<name>", "to_route": "event_detail"},
]

# Page Controllers
page_controllers = {
    "event_detail": "bloomers.www.event_detail.get_context",
}

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "bloomers/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {"Bloomers Events" : "bloomers_land_school/doctype/bloomers_events/bloomers_events.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "bloomers/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# Disabled to avoid conflicts with explicit www routing
# website_generators = ["Bloomers Events"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "bloomers.utils.jinja_methods",
# 	"filters": "bloomers.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "bloomers.install.before_install"
# after_install = "bloomers.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "bloomers.uninstall.before_uninstall"
# after_uninstall = "bloomers.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "bloomers.utils.before_app_install"
# after_app_install = "bloomers.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "bloomers.utils.before_app_uninstall"
# after_app_uninstall = "bloomers.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "bloomers.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"bloomers.tasks.all"
# 	],
# 	"daily": [
# 		"bloomers.tasks.daily"
# 	],
# 	"hourly": [
# 		"bloomers.tasks.hourly"
# 	],
# 	"weekly": [
# 		"bloomers.tasks.weekly"
# 	],
# 	"monthly": [
# 		"bloomers.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "bloomers.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "bloomers.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "bloomers.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["bloomers.utils.before_request"]
# after_request = ["bloomers.utils.after_request"]

# Job Events
# ----------
# before_job = ["bloomers.utils.before_job"]
# after_job = ["bloomers.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"bloomers.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# More detailed Content Security Policy
csp_policy = "; ".join([
    "default-src 'self'",
    "script-src 'self' *.googleapis.com cdn.jsdelivr.net",
    "style-src 'self' *.googleapis.com cdn.jsdelivr.net",
    "font-src 'self' data: *.googleapis.com *.gstatic.com",
    "img-src 'self' data: blob: *.googleapis.com",
    "form-action 'self'",
    "connect-src 'self' wss:",
    "frame-src 'self' https://www.youtube.com"
])

response_headers = [
    ('X-Frame-Options', 'SAMEORIGIN'),
    ('X-Content-Type-Options', 'nosniff'),
    ('X-XSS-Protection', '1; mode=block'),
    ('Strict-Transport-Security', 'max-age=31536000; includeSubDomains'),
    ('Referrer-Policy', 'same-origin'),
    ('Content-Security-Policy', csp_policy),
    ('Permissions-Policy', 'geolocation=(), microphone=(), camera=()')
]

def update_website_context(context):
    context["http_headers"] = {
        "Content-Security-Policy": "default-src 'self'; script-src 'self' https://trusted-cdn.com; object-src 'none'; base-uri 'self';",
        "X-Content-Type-Options": "nosniff",
        "X-Frame-Options": "DENY",
        "X-XSS-Protection": "1; mode=block",
        "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
        "Referrer-Policy": "no-referrer-when-downgrade"
    }

# Workspace
workspace_info = {
    "Bloomers Land School": {
        "category": "Modules",
        "icon": "education",
        "module": "Bloomers Land School",
        "type": "module",
        "label": "Bloomers Land School"
    }
}
