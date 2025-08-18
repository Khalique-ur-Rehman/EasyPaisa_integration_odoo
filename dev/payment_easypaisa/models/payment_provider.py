from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    code = fields.Selection(
        selection_add=[('easypaisa', 'EasyPaisa')],
        ondelete={'easypaisa': 'set default'}
    )

    easypaisa_merchant_id = fields.Char(
        string="Merchant ID",
        help="Your EasyPaisa Merchant ID"
    )

    easypaisa_merchant_key = fields.Char(
        string="Merchant Key",
        help="Your EasyPaisa Merchant Secret Key"
    )

    easypaisa_sandbox_url = fields.Char(
        string="Sandbox URL",
        default="https://sandbox.easypaisa.com.pk/easypay",
        help="EasyPaisa Sandbox API URL"
    )

    easypaisa_production_url = fields.Char(
        string="Production URL",
        default="https://easypaisa.com.pk/easypay",
        help="EasyPaisa Production API URL"
    )

    # Supported currencies: only PKR
    def _get_supported_currencies(self):
        supported_currencies = super()._get_supported_currencies()
        if self.code == 'easypaisa':
            return supported_currencies.filtered(lambda c: c.name == 'PKR')
        return supported_currencies

    def _easypaisa_get_api_url(self):
        """ Return the appropriate API URL based on state """
        self.ensure_one()
        return self.easypaisa_production_url if self.state == 'enabled' else self.easypaisa_sandbox_url

    @api.constrains('easypaisa_merchant_id', 'easypaisa_merchant_key')
    def _check_easypaisa_credentials(self):
        for provider in self:
            if provider.code == 'easypaisa' and provider.state != 'disabled':
                if not provider.easypaisa_merchant_id or not provider.easypaisa_merchant_key:
                    raise ValidationError(_("Both Merchant ID and Merchant Key are required for EasyPaisa when it's enabled."))
