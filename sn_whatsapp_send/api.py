import frappe
from frappe import _
import requests

@frappe.whitelist()
def send_whatsapp_message(doctype, docname, mobile_number, message):
    """
    API endpoint called from Frontend Dialog to send WhatsApp message.
    """
    if not mobile_number:
        frappe.throw(_("Mobile number is required to send a WhatsApp message."))
    
    if not message:
        frappe.throw(_("Message cannot be empty."))

    try:
        # TODO: Implement your actual WhatsApp API Provider logic here.
        # This is a generic placeholder for API calls (Meta Cloud API, Twilio, WATI, etc.)
        
        # Example for Meta Cloud API:
        # api_url = "https://graph.facebook.com/v17.0/YOUR_PHONE_NUMBER_ID/messages"
        # headers = {
        #     "Authorization": "Bearer YOUR_ACCESS_TOKEN",
        #     "Content-Type": "application/json"
        # }
        # payload = {
        #     "messaging_product": "whatsapp",
        #     "to": mobile_number,
        #     "type": "text",
        #     "text": {"body": message}
        # }
        # response = requests.post(api_url, headers=headers, json=payload)
        # response.raise_for_status()

        # For demonstration purposes, we are just logging it to the document's timeline.
        frappe.get_doc({
            "doctype": "Communication",
            "communication_type": "Comment",
            "comment_type": "Info",
            "reference_doctype": doctype,
            "reference_name": docname,
            "content": f"WhatsApp Message simulated/sent to {mobile_number}: <br>{message}",
        }).insert(ignore_permissions=True)

        return {"status": "success", "message": _("WhatsApp Message Sent Successfully!")}

    except Exception as e:
        frappe.log_error(message=frappe.get_traceback(), title="WhatsApp API Error")
        return {"status": "error", "message": str(e)}
