app_name = "vasani"
app_title = "Vasani"
app_publisher = "abhishekbhavsar2692@gmail.com"
app_description = "vasani pips"
app_email = "abhishekbhavsar2692@gmail.com"
app_license = "mit"



# hooks.py

# Add Mixture Batch Link field in BOM
# Patches
# after_migrate = ["vasani.vasani.doctype.custom.add_mixture_batch_in_bom.add_mixture_batch_field"]
# after_migrate = [
#     "vasani.vasani.doctype.custom.add_mixture_batch_in_workorder.add_mixture_batch_field_in_workorder"
# ]
# after_migrate = [
#     "vasani.vasani.doctype.custom.add_mixture_batch_in_productionplan.add_mixture_batch_field_in_productionplan"
# ]

# after_migrate = [
#     "vasani.vasani.doctype.custom.add_Cutting_Log_in_oprationworkstation.add_cutting_log_field"
# ]

# after_migrate = [
#     "vasani.vasani.doctype.custom.add_socketing_threading_log_in_operation.add_socketing_threading_log_field"
# ]
# after_migrate = [
#     "vasani.vasani.doctype.custom.add_socketing_threading_log_in_workstation.add_socketing_threading_log_field"
# ]



# hooks.py

after_migrate = [
    "vasani.custom.add_Cutting_Log_in_oprationworkstation.add_cutting_log_field"
]
after_migrate = [
    "vasani.custom.add_mixture_batch_in_workorder.add_mixture_batch_field_in_workorder"
]
after_migrate = [
    "vasani.custom.add_mixture_batch_in_productionplan.add_mixture_batch_field_in_productionplan"
]
after_migrate = [
    "vasani.custom.add_Cutting_Log_in_oprationworkstation.add_cutting_log_field"
]
after_migrate = [
    "vasani.custom.add_socketing_threading_log_in_operation.add_socketing_threading_log_field"
]
after_migrate = [
    "vasani.custom.add_socketing_threading_log_in_workstation.add_socketing_threading_log_field"
]
# run only after install/migrate
after_migrate = [
    "vasani.custom.add_Extrusion_Log_in_workstation.add_extrusion_log_field"
]

# doc_events = {
# 	"Work Order": {
# 		"on_update_after_submit": "vasani.custom.add_compound_storage_in_workorder.update_consumed_qty_for_required_items"
# 	}
# }




# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "vasani",
# 		"logo": "/assets/vasani/logo.png",
# 		"title": "Vasani",
# 		"route": "/vasani",
# 		"has_permission": "vasani.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/vasani/css/vasani.css"
# app_include_js = "/assets/vasani/js/vasani.js"

# include js, css files in header of web template
# web_include_css = "/assets/vasani/css/vasani.css"
# web_include_js = "/assets/vasani/js/vasani.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "vasani/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "vasani/public/icons.svg"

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
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "vasani.utils.jinja_methods",
# 	"filters": "vasani.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "vasani.install.before_install"
# after_install = "vasani.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "vasani.uninstall.before_uninstall"
# after_uninstall = "vasani.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "vasani.utils.before_app_install"
# after_app_install = "vasani.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "vasani.utils.before_app_uninstall"
# after_app_uninstall = "vasani.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "vasani.notifications.get_notification_config"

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
# 		"vasani.tasks.all"
# 	],
# 	"daily": [
# 		"vasani.tasks.daily"
# 	],
# 	"hourly": [
# 		"vasani.tasks.hourly"
# 	],
# 	"weekly": [
# 		"vasani.tasks.weekly"
# 	],
# 	"monthly": [
# 		"vasani.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "vasani.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "vasani.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "vasani.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["vasani.utils.before_request"]
# after_request = ["vasani.utils.after_request"]

# Job Events
# ----------
# before_job = ["vasani.utils.before_job"]
# after_job = ["vasani.utils.after_job"]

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
# 	"vasani.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

