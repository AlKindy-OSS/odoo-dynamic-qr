# -*- coding: utf-8 -*-
{
    'name': 'Dynamic QR',
    'version': '19.0.1.0.2',
    'category': 'Customizations',
    'summary': 'إنشاء رموز QR ديناميكية للمنتجات',
    'author': 'Kindi',
    'website': 'https://kindi.sa',
    'license': 'LGPL-3',
    'depends': ['product', 'website_sale'],
    'external_dependencies': {
        'python': ['qrcode'],
    },
    'data': [
        'views/product_template_views.xml',
        'views/product_qr_templates.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
