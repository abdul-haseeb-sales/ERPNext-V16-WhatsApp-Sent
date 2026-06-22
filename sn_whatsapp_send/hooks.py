app_name = "sn_whatsapp_send"
app_title = "Sysnova WhatsApp Send"
app_publisher = "Sysnova Solutions"
app_description = "Send Quotations and Invoices via WhatsApp from ERPNext v16"
app_email = "info@sysnovasolutions.com"
app_license = "mit"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/sn_whatsapp_send/css/sn_whatsapp_send.css"
# app_include_js = "/assets/sn_whatsapp_send/js/sn_whatsapp_send.js"

# Document Events
# ---------------
# Hook on document methods and events

# doctype_js = {"doctype" : "public/js/doctype.js"}
doctype_js = {
    "Quotation": "public/js/quotation.js",
    "Sales Invoice": "public/js/sales_invoice.js"
}
