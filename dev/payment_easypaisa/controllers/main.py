import logging
import pprint
from werkzeug.exceptions import Forbidden

from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class EasyPaisaController(http.Controller):
    _return_url = '/payment/easypaisa/return'
    _cancel_url = '/payment/easypaisa/cancel'
    _webhook_url = '/payment/easypaisa/webhook'

    @http.route(_return_url, type='http', auth='public', methods=['GET', 'POST'], csrf=False)
    def easypaisa_return_from_checkout(self, **post):
        """ Process return from EasyPaisa """
        _logger.info("EasyPaisa: Return from checkout with data:\n%s", pprint.pformat(post))

        # Process the notification data
        request.env['payment.transaction'].sudo()._handle_notification_data('easypaisa', post)

        return request.redirect('/payment/status')

    @http.route(_cancel_url, type='http', auth='public', methods=['GET', 'POST'], csrf=False)
    def easypaisa_cancel_from_checkout(self, **post):
        """ Process cancellation from EasyPaisa """
        _logger.info("EasyPaisa: Cancel from checkout with data:\n%s", pprint.pformat(post))

        # Process the notification data
        request.env['payment.transaction'].sudo()._handle_notification_data('easypaisa', post)

        return request.redirect('/shop/payment')

    @http.route(_webhook_url, type='http', auth='public', methods=['POST'], csrf=False)
    def easypaisa_webhook(self, **post):
        """ Process webhook from EasyPaisa """
        _logger.info("EasyPaisa: Webhook notification with data:\n%s", pprint.pformat(post))

        # Process the notification data
        request.env['payment.transaction'].sudo()._handle_notification_data('easypaisa', post)

        return "OK"