# -*- coding: utf-8 -*-
{
    'name': 'Dynamic QR',
    'version': '19.0.1.0.3',
    'category': 'Website/Website',
    'summary': 'Dynamic QR codes for products — scan once, redirect anywhere | رموز QR ديناميكية للمنتجات',
    'description': '',
    'author': 'AlKindy — مؤسسة مغامرة السفر للسياحة',
    'website': 'https://alkindy.tech',
    'license': 'LGPL-3',
    'depends': ['product', 'website_sale'],
    'external_dependencies': {
        'python': ['qrcode'],
    },
    'data': [
        'views/product_template_views.xml',
        'views/product_qr_templates.xml',
    ],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': False,
    'auto_install': False,
}
