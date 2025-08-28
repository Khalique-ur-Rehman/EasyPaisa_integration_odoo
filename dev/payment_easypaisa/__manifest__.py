{
    "name": "EasyPaisa Payment Gateway",
    "version": "1.0",
    "category": "Accounting/Payment Acquirers",
    "summary": "Integrate EasyPaisa as a payment acquirer",
    "description": "EasyPaisa Payment Gateway Integration for Odoo 17.",
    "depends": ["payment"],
    "data": [
        "data/payment_provider_data.xml",
        "views/payment_easypaisa_templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            # Add frontend JS/CSS if needed
        ],
        "web.assets_backend": [
            # Add backend JS/CSS if needed
        ],
    },
    "images": ["static/description/icon.png"],
    "installable": True,
    "application": False,
    "license": "LGPL-3",
}
