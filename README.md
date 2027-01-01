# مولّد الباركود ومحوّل الشفافية

برنامج سطح مكتب بواجهة عربية (Python و Tkinter) فيه تبويبان.

*A small desktop tool: barcode PNG generator and white-background remover.*

## ⬇️ التحميل · Download
**[تحميل البرنامج لويندوز (v1.0.0)](https://github.com/appworks100-ctrl/barcode-generator-transparent-png-maker/releases/latest)** — ملف EXE جاهز، لا يحتاج إلى Python.

الملف غير موقَّع رقمياً، لذلك قد تظهر رسالة SmartScreen: اضغط **More info** ثم **Run anyway**. بصمة SHA-256 مذكورة في صفحة الإصدار.

| مولّد الباركود | محوّل الشفافية |
|---|---|
| ![تبويب مولّد الباركود](screenshots/barcode-generator.png) | ![تبويب محوّل الشفافية](screenshots/transparency-converter.png) |

## مولّد الباركود
- الأنواع: Code128 و Code39 و EAN-13 و UPC.
- ملاحظة: الخياران `code128a` و `code128b` في القائمة لا يعملان حالياً ويظهران رسالة خطأ؛ استخدم `code128`.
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
