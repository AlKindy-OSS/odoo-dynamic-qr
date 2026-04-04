# -*- coding: utf-8 -*-
import io
import base64
import re
import qrcode
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    custom_url_slug = fields.Char(
        string='Custom URL Slug',
        help='Enter custom URL ending',
        copy=False,
    )
    full_custom_url = fields.Char(
        string='Full Custom URL',
        compute='_compute_full_custom_url',
        store=False,
    )
    default_product_url = fields.Char(
        string='Default Product URL',
        compute='_compute_default_product_url',
        store=False,
    )
    product_qr_code = fields.Binary(
        string='Product QR Code',
        compute='_compute_product_qr_code',
        store=False,
    )
    qr_code_url = fields.Char(
        string='QR Code URL',
        compute='_compute_qr_code_url',
        store=False,
    )

    @api.onchange('custom_url_slug')
    def _onchange_custom_url_slug(self):
        if self.custom_url_slug:
            self.custom_url_slug = self.custom_url_slug.replace(' ', '-')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('custom_url_slug'):
                vals['custom_url_slug'] = vals['custom_url_slug'].replace(' ', '-')
        return super().create(vals_list)

    def write(self, vals):
        if vals.get('custom_url_slug'):
            vals['custom_url_slug'] = vals['custom_url_slug'].replace(' ', '-')
        return super().write(vals)

    @api.depends('custom_url_slug')
    def _compute_full_custom_url(self):
        base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
        for record in self:
            if record.custom_url_slug:
                record.full_custom_url = f"{base_url}/p/{record.custom_url_slug}"
            else:
                record.full_custom_url = False

    def _compute_default_product_url(self):
        base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
        for record in self:
            if record.id:
                record.default_product_url = f"{base_url}/shop/product/{record.id}"
            else:
                record.default_product_url = False

    def _compute_qr_code_url(self):
        base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
        for record in self:
            if record.id:
                record.qr_code_url = f"{base_url}/qr/{record.id}"
            else:
                record.qr_code_url = False

    def _compute_product_qr_code(self):
        base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
        for record in self:
            if record.id:
                qr_url = f"{base_url}/qr/{record.id}"
                qr = qrcode.QRCode(
                    version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_L,
                    box_size=10,
                    border=4,
                )
                qr.add_data(qr_url)
                qr.make(fit=True)
                img = qr.make_image(fill_color="black", back_color="white")
                buffer = io.BytesIO()
                img.save(buffer, format='PNG')
                record.product_qr_code = base64.b64encode(buffer.getvalue())
            else:
                record.product_qr_code = False

    @api.constrains('custom_url_slug')
    def _check_custom_url_slug(self):
        pattern = r'^[a-zA-Z0-9_-]+$'
        for record in self:
            if record.custom_url_slug:
                if not re.match(pattern, record.custom_url_slug):
                    raise ValidationError(
                        'الرابط المخصص يجب أن يحتوي فقط على حروف إنجليزية، أرقام، شرطات (-) أو شرطات سفلية (_)'
                    )
                existing = self.search([
                    ('custom_url_slug', '=', record.custom_url_slug),
                    ('id', '!=', record.id)
                ])
                if existing:
                    raise ValidationError(
                        f'الرابط المخصص "{record.custom_url_slug}" مستخدم بالفعل في منتج آخر'
                    )
