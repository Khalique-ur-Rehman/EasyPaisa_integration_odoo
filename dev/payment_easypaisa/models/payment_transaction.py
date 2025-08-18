from odoo import fields, models

class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    # Optional: Store EasyPaisa transaction ID
    easypaisa_transaction_id = fields.Char(string='EasyPaisa Transaction ID')

    def _get_specific_rendering_values(self, processing_values):
        """ Return values to be passed to the EasyPaisa payment form """
        self.ensure_one()
        if self.provider_code != 'easypaisa':
            return super()._get_specific_rendering_values(processing_values)

        return {
            'merchant_id': self.acquirer_id.easypaisa_merchant_id,
            'order_id': self.reference,
            'amount': '%.2f' % self.amount,
            'currency': self.currency_id.name,
            'return_url': self._get_return_url(),
            'cancel_url': self._get_cancel_url(),
            'callback_url': self._get_callback_url(),
            'hash': self._generate_easypaisa_hash(),  # You’d define this method
        }

    def _get_callback_url(self):
        return '/payment/easypaisa/callback'

    def _get_return_url(self):
        return '/payment/status'  # Or your own success page

    def _get_cancel_url(self):
        return '/payment/status?cancelled=1'

    def _generate_easypaisa_hash(self):
        """ Generate EasyPaisa secure hash — implement per their API """
        return "hashed_string"
