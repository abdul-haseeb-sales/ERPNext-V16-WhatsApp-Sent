# ERPNext v16 WhatsApp Send App

[![Frappe Framework](https://img.shields.io/badge/Frappe-v16-blue.svg)](https://frappeframework.com/)
[![ERPNext](https://img.shields.io/badge/ERPNext-v16-brightgreen.svg)](https://erpnext.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A custom Frappe App for ERPNext v16 that adds a **"Send by WhatsApp"** button to the Quotation and Sales Invoice forms.

## Features

- ✅ **One-Click Button:** Adds a custom button under the "Actions" menu on submitted Quotations and Sales Invoices.
- ✅ **Dynamic Dialog:** Opens a Frappe Dialog fetching the customer's mobile number and auto-generating a message template.
- ✅ **Customizable API Backend:** A centralized Python backend (`api.py`) where you can plug in your preferred WhatsApp API provider (Meta Cloud API, Twilio, WATI, etc.).
- ✅ **Timeline Logging:** Automatically logs the sent message to the document's timeline (Comments).

## Installation

Run these commands inside your Frappe Bench directory on your Ubuntu server:

```bash
# Fetch the app from GitHub
bench get-app https://github.com/abdul-haseeb-sales/ERPNext-V16-WhatsApp-Sent.git

# Install the app on your site
bench --site your-site.com install-app sn_whatsapp_send

# Clear cache and restart
bench clear-cache
bench restart
```

## Configuration (API Provider)

By default, the backend API (`sn_whatsapp_send/api.py`) contains a generic placeholder for the WhatsApp API request. 
You must edit this file to integrate your specific provider (e.g., Meta WhatsApp Cloud API).

1. Open `sn_whatsapp_send/sn_whatsapp_send/api.py`
2. Locate the `send_whatsapp_message` function.
3. Uncomment and configure the `requests.post` block with your API credentials and endpoints.

## Usage

1. Go to any **Submitted** Quotation or Sales Invoice.
2. Click the **Actions** button in the top right corner.
3. Click **Send by WhatsApp**.
4. Confirm the mobile number and message in the dialog.
5. Click **Send**.

## License

MIT License. Free to use and modify.
