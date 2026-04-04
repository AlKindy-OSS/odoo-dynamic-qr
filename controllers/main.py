# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class DynamicQRController(http.Controller):

    @http.route('/qr/<int:product_id>', type='http', auth='public', website=True)
    def qr_redirect(self, product_id, **kwargs):
        product = request.env['product.template'].sudo().browse(product_id)
        if not product.exists():
            return request.not_found()
        if product.custom_url_slug:
            return request.redirect(f'/p/{product.custom_url_slug}', code=302)
        return request.redirect(f'/shop/product/{product_id}', code=302)

    @http.route('/p/<string:custom_slug>', type='http', auth='public', website=True)
    def custom_url_redirect(self, custom_slug, **kwargs):
        product = request.env['product.template'].sudo().search([
            ('custom_url_slug', '=', custom_slug)
        ], limit=1)
        
        if product:
            return request.redirect(f'/shop/product/{product.id}', code=302)
        
        return request.not_found()
