# -*- coding: utf-8 -*-
import io
import base64
import logging
import re
import qrcode
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    custom_url_slug = fields.Char(
        string='Custom URL Slug',
        help='Enter custom URL ending for this product',
        copy=False,
        size=100,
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
        store=True,
    )
    qr_code_url = fields.Char(
        string='QR Code URL',
        compute='_compute_qr_code_url',
        store=False,
    )

    def _get_base_url(self):
        return self.env['ir.config_parameter'].sudo().get_param('web.base.url')

    @staticmethod
    def _normalize_slug(slug):
        if slug:
            return slug.strip().replace(' ', '-')
        return slug

    @api.onchange('custom_url_slug')
    def _onchange_custom_url_slug(self):
        if self.custom_url_slug:
            self.custom_url_slug = self._normalize_slug(self.custom_url_slug)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('custom_url_slug'):
                vals['custom_url_slug'] = self._normalize_slug(vals['custom_url_slug'])
        return super().create(vals_list)

    def write(self, vals):
        if vals.get('custom_url_slug'):
            vals['custom_url_slug'] = self._normalize_slug(vals['custom_url_slug'])
        return super().write(vals)

    @api.depends('custom_url_slug')
    def _compute_full_custom_url(self):
        base_url = self._get_base_url()
        for record in self:
            if record.custom_url_slug:
                record.full_custom_url = f"{base_url}/p/{record.custom_url_slug}"
            else:
                record.full_custom_url = False

    @api.depends('custom_url_slug')
    def _compute_default_product_url(self):
        base_url = self._get_base_url()
        for record in self:
            if record.id:
                record.default_product_url = f"{base_url}/shop/product/{record.id}"
            else:
                record.default_product_url = False

    @api.depends('custom_url_slug')
    def _compute_qr_code_url(self):
        base_url = self._get_base_url()
        for record in self:
            if record.id:
                record.qr_code_url = f"{base_url}/qr/{record.id}"
            else:
                record.qr_code_url = False

    @api.depends('custom_url_slug')
    def _compute_product_qr_code(self):
        base_url = self._get_base_url()
        for record in self:
            if record.id:
                try:
                    qr_url = f"{base_url}/qr/{record.id}"
                    qr = qrcode.QRCode(
                        version=1,
                        error_correction=qrcode.constants.ERROR_CORRECT_M,
                        box_size=10,
                        border=4,
                    )
                    qr.add_data(qr_url)
                    qr.make(fit=True)
                    img = qr.make_image(fill_color="black", back_color="white")
                    buffer = io.BytesIO()
                    img.save(buffer, format='PNG')
                    record.product_qr_code = base64.b64encode(buffer.getvalue())
                except Exception:
                    _logger.warning("Failed to generate QR code for product %s", record.id, exc_info=True)
                    record.product_qr_code = False
            else:
                record.product_qr_code = False

    @api.constrains('custom_url_slug')
    def _check_custom_url_slug(self):
        pattern = r'^[a-zA-Z0-9_-]+$'
        slugs_to_check = {}
        for record in self:
            if record.custom_url_slug:
                if not re.match(pattern, record.custom_url_slug):
                    raise ValidationError(
                        _('Custom URL slug must contain only English letters, numbers, hyphens (-) or underscores (_)')
                    )
                if record.custom_url_slug in slugs_to_check:
                    raise ValidationError(
                        _('Custom URL slug "%(slug)s" is duplicated in the same batch',
                          slug=record.custom_url_slug)
                    )
                slugs_to_check[record.custom_url_slug] = record.id

        if slugs_to_check:
            existing = self.search([
                ('custom_url_slug', 'in', list(slugs_to_check.keys())),
                ('id', 'not in', self.ids),
            ])
            for rec in existing:
                raise ValidationError(
                    _('Custom URL slug "%(slug)s" is already used by another product',
                      slug=rec.custom_url_slug)
                )
