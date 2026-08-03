# رموز QR الديناميكية | Dynamic QR

> مشروع مفتوح المصدر من **[الكِندِي OSS](https://github.com/AlKindy-OSS)** —
> مشاريع المصدر المفتوح لـ[الكِندِي](https://alkindy.tech)، مسارِ تقنية المعلومات
> في مؤسسة مغامرة السفر للسياحة (س.ت 4030503129)، جدة، السعودية.
>
> An open source project by **AlKindy OSS** — the open source projects of **AlKindy**,
> the IT division of مؤسسة مغامرة السفر للسياحة (Saudi CR 4030503129), Jeddah, Saudi Arabia.

---

## ما يفعله

وحدة لـ**Odoo 19** تولّد لكل منتج رمز QR بعنوانٍ قصيرٍ مخصَّص (‏slug) يحوّل إلى
صفحة المنتج في المتجر. العنوان القصير يبقى ثابتاً في الرمز المطبوع بينما تتغيّر
وجهته من داخل Odoo — فلا يُعاد طبع الرمز عند تغيّر الوجهة.

- حقلُ عنوانٍ قصير على المنتج، ورمز QR يُولَّد منه.
- متحكّمٌ عامّ يستقبل العنوان القصير ويحوّل إلى صفحة المنتج.
- عرض الرمز في نموذج المنتج.
- ترجمة عربية كاملة (`i18n/ar.po`).

**يعتمد على:** `product` · `website_sale`

## التركيب

```bash
cp -r odoo-dynamic-qr /path/to/odoo/addons/dynamic_qr
```

ثم حدّث قائمة التطبيقات وركّب **Dynamic QR**.

## الترخيص

**LGPL-3.0** — انظر [`LICENSE`](LICENSE) و[`COPYING`](COPYING).
