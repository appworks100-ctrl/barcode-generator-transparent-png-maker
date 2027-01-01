# مولّد الباركود ومحوّل الشفافية

برنامج سطح مكتب بواجهة عربية (Python و Tkinter) فيه تبويبان.

*A small desktop tool: barcode PNG generator and white-background remover.*

## مولّد الباركود
- الأنواع: Code128 (و A و B) و Code39 و EAN-13 و UPC.
- التحكم في سمك الخطوط والارتفاع والهامش، مع معاينة قبل الحفظ بصيغة PNG.

## محوّل الخلفية البيضاء إلى شفافة
اختر صورة PNG، فيجعل البكسلات البيضاء أو القريبة من الأبيض (240 فأكثر) شفافة ويحفظ صورة جديدة. البياض داخل الرسم نفسه يصبح شفافاً أيضاً.

## التشغيل
```bash
pip install python-barcode pillow
python AppV1.py
```
عند المعاينة ينشئ البرنامج ملف `temp_preview.png` في المجلد الحالي.

## الرخصة · License
[MIT](LICENSE) © 2026 appworks100-ctrl
