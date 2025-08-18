{
    'name': 'EasyPaisa Payment Gateway',
    'version': '17.0.1.0.0',
    'category': 'Accounting/Payment Providers',
    'summary': 'Payment Provider: EasyPaisa',
    'description': """EasyPaisa Payment Gateway integration for Odoo""",
    'depends': ['payment'],
    'data': [
        'views/payment_easypaisa_templates.xml',
        'views/payment_provider_views.xml',
        'data/payment_provider_data.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}