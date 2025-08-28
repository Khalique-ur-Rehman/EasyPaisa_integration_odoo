from odoo import http
from odoo.http import request

class EasyPaisaController(http.Controller):

    @http.route(['/payment/easypaisa/return'], type='http', auth='public', csrf=False)
    def easypaisa_return(self, **post):
        # Handle the response from EasyPaisa
        reference = post.get('reference')
        tx = request.env['payment.transaction'].sudo().search([('reference', '=', reference)])
        if not tx:
            return "Transaction not found"

        # Add validation logic here
        if post.get('status') == 'success':
            tx._set_done()
        else:
            tx._set_canceled()

        return request.redirect('/payment/status')
