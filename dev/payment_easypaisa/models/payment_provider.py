from odoo import models, fields
from odoo.addons.payment.models.payment_provider import PaymentProvider


class PaymentProviderEasyPaisa(PaymentProvider):
    _inherit = 'payment.provider'

    code = 'easypaisa'  # REQUIRED: this registers the provider!

    easypaisa_merchant_id = fields.Char("EasyPaisa Merchant ID")
    easypaisa_api_key = fields.Char("EasyPaisa API Key")

    def _get_specific_views(self):
        views = super()._get_specific_views()
        if self.code == 'easypaisa':
            views['form'] = 'payment_easypaisa.payment_provider_form_easypaisa'
        return views
