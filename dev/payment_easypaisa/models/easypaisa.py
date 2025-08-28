from odoo import models, fields
from odoo.exceptions import ValidationError  # ✅ Correct import

class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    code = fields.Selection(selection_add=[('easypaisa', "EasyPaisa")], ondelete={'easypaisa': 'set default'})
    easypaisa_merchant_id = fields.Char("EasyPaisa Merchant ID")
    easypaisa_api_key = fields.Char("EasyPaisa API Key")

    def _get_easypaisa_urls(self):
        return {
            'production': 'https://easypaisa_api_url/live',
            'sandbox': 'https://easypaisa_api_url/sandbox'
        }

    def easypaisa_form_generate_values(self, values):
        # Build the payload to send to EasyPaisa
        base_url = self.get_base_url()
        return_url = f'{base_url}/payment/easypaisa/return'
        payload = {
            'merchant_id': self.easypaisa_merchant_id,
            'amount': values['amount'],
            'currency': values['currency'] and values['currency'].name or 'PKR',
            'reference': values['reference'],
            'return_url': return_url,
        }
        return payload
