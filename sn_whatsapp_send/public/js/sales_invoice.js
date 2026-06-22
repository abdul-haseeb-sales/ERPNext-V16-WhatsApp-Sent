frappe.ui.form.on('Sales Invoice', {
    refresh: function(frm) {
        // Show button only if document is submitted (docstatus == 1)
        if (!frm.doc.__islocal && frm.doc.docstatus === 1) {
            frm.add_custom_button(__('Send by WhatsApp'), function() {
                open_whatsapp_dialog(frm);
            }, __('Actions'));
        }
    }
});

function open_whatsapp_dialog(frm) {
    // Fetch contact details if available
    let mobile_no = frm.doc.contact_mobile || frm.doc.mobile_no || "";
    let customer_name = frm.doc.customer_name || frm.doc.customer;
    let default_message = `Hello ${customer_name},\n\nYour Invoice ${frm.doc.name} for the amount of ${frm.doc.grand_total} has been generated.\n\nPlease process the payment at your earliest convenience.\n\nThank you!`;

    let d = new frappe.ui.Dialog({
        title: __('Send Invoice via WhatsApp'),
        fields: [
            {
                label: 'Mobile Number',
                fieldname: 'mobile_number',
                fieldtype: 'Data',
                reqd: 1,
                default: mobile_no,
                description: 'Enter number with country code (e.g., +923001234567)'
            },
            {
                label: 'Message',
                fieldname: 'message',
                fieldtype: 'Text',
                reqd: 1,
                default: default_message
            }
        ],
        size: 'small',
        primary_action_label: __('Send'),
        primary_action(values) {
            frappe.call({
                method: "sn_whatsapp_send.sn_whatsapp_send.api.send_whatsapp_message",
                args: {
                    doctype: frm.doc.doctype,
                    docname: frm.doc.name,
                    mobile_number: values.mobile_number,
                    message: values.message
                },
                freeze: true,
                freeze_message: __('Sending WhatsApp Message...'),
                callback: function(r) {
                    if (!r.exc && r.message && r.message.status === 'success') {
                        frappe.show_alert({message: __('WhatsApp sent successfully'), indicator: 'green'});
                        frm.reload_doc();
                        d.hide();
                    } else {
                        frappe.msgprint({
                            title: __('Error'),
                            indicator: 'red',
                            message: r.message ? r.message.message : __('Failed to send message.')
                        });
                    }
                }
            });
        }
    });

    d.show();
}
