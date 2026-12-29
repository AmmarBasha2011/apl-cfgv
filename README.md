Last updated: 2026-12-10

# مكتبة cfgv للغة APL

مكتبة cfgv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cfgv`.

## التثبيت

```
عمار مكتبة تحميل cfgv
```

أو من داخل مشروعك:

```apl
استورد cfgv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cfgv`، فلازم تكون متسطبة:

```
pip install cfgv
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 71، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كفجف_ابلي_ديفاولتس` | `cfgv.apply_defaults` | دالة |
| `كفجف_احذف_ديفاولتس` | `cfgv.remove_defaults` | دالة |
| `كفجف_اري` | `cfgv.Array` | دالة |
| `كفجف_اري_ابلي_ديفاولتس` | `cfgv.Array.apply_defaults` | دالة |
| `كفجف_اري_احذف_ديفاولتس` | `cfgv.Array.remove_defaults` | دالة |
| `كفجف_اري_تشيك` | `cfgv.Array.check` | دالة |
| `كفجف_تشيك_أي` | `cfgv.check_any` | دالة |
| `كفجف_تشيك_اري` | `cfgv.check_array` | دالة |
| `كفجف_تشيك_اند` | `cfgv.check_and` | دالة |
| `كفجف_تشيك_ريجيكس` | `cfgv.check_regex` | دالة |
| `كفجف_تشيك_نوع` | `cfgv.check_type` | دالة |
| `كفجف_تشيك_واحد_من` | `cfgv.check_one_of` | دالة |
| `كفجف_حمّل_فروم_فيلينام` | `cfgv.load_from_filename` | دالة |
| `كفجف_ريريس_اس` | `cfgv.reraise_as` | دالة |
| `كفجف_ريكويريد` | `cfgv.Required` | دالة |
| `كفجف_ريكويريد_ابلي_افتراضي` | `cfgv.Required.apply_default` | دالة |
| `كفجف_ريكويريد_احذف_افتراضي` | `cfgv.Required.remove_default` | دالة |
| `كفجف_ريكويريد_تشيك` | `cfgv.Required.check` | دالة |
| `كفجف_ريكويريد_ريكورس` | `cfgv.RequiredRecurse` | دالة |
| `كفجف_ريكويريد_ريكورس_ابلي_افتراضي` | `cfgv.RequiredRecurse.apply_default` | دالة |
| `كفجف_ريكويريد_ريكورس_احذف_افتراضي` | `cfgv.RequiredRecurse.remove_default` | دالة |
| `كفجف_ريكويريد_ريكورس_تشيك` | `cfgv.RequiredRecurse.check` | دالة |
| `كفجف_طبّق` | `cfgv.Map` | دالة |
| `كفجف_طبّق_ابلي_ديفاولتس` | `cfgv.Map.apply_defaults` | دالة |
| `كفجف_طبّق_احذف_ديفاولتس` | `cfgv.Map.remove_defaults` | دالة |
| `كفجف_طبّق_تشيك` | `cfgv.Map.check` | دالة |
| `كفجف_فاليدات` | `cfgv.validate` | دالة |
| `كفجف_فاليدات_كونتيكست` | `cfgv.validate_context` | دالة |
| `كفجف_فاليداتيون_خطأ` | `cfgv.ValidationError` | دالة |
| `كفجف_كونديتيونال` | `cfgv.Conditional` | دالة |
| `كفجف_كونديتيونال_ابلي_افتراضي` | `cfgv.Conditional.apply_default` | دالة |
| `كفجف_كونديتيونال_احذف_افتراضي` | `cfgv.Conditional.remove_default` | دالة |
| `كفجف_كونديتيونال_تشيك` | `cfgv.Conditional.check` | دالة |
| `كفجف_كونديتيونال_ريكورس` | `cfgv.ConditionalRecurse` | دالة |
| `كفجف_كونديتيونال_ريكورس_ابلي_افتراضي` | `cfgv.ConditionalRecurse.apply_default` | دالة |
| `كفجف_كونديتيونال_ريكورس_احذف_افتراضي` | `cfgv.ConditionalRecurse.remove_default` | دالة |
| `كفجف_كونديتيونال_ريكورس_تشيك` | `cfgv.ConditionalRecurse.check` | دالة |
| `كفجف_كونديتيونال_وبتيونال` | `cfgv.ConditionalOptional` | دالة |
| `كفجف_كونديتيونال_وبتيونال_ابلي_افتراضي` | `cfgv.ConditionalOptional.apply_default` | دالة |
| `كفجف_كونديتيونال_وبتيونال_احذف_افتراضي` | `cfgv.ConditionalOptional.remove_default` | دالة |
| `كفجف_كونديتيونال_وبتيونال_تشيك` | `cfgv.ConditionalOptional.check` | دالة |
| `كفجف_مفتاح_قيمة_طبّق` | `cfgv.KeyValueMap` | دالة |
| `كفجف_مفتاح_قيمة_طبّق_ابلي_ديفاولتس` | `cfgv.KeyValueMap.apply_defaults` | دالة |
| `كفجف_مفتاح_قيمة_طبّق_احذف_ديفاولتس` | `cfgv.KeyValueMap.remove_defaults` | دالة |
| `كفجف_مفتاح_قيمة_طبّق_تشيك` | `cfgv.KeyValueMap.check` | دالة |
| `كفجف_نو_اديتيونال_مفاتيح` | `cfgv.NoAdditionalKeys` | دالة |
| `كفجف_نو_اديتيونال_مفاتيح_ابلي_افتراضي` | `cfgv.NoAdditionalKeys.apply_default` | دالة |
| `كفجف_نو_اديتيونال_مفاتيح_احذف_افتراضي` | `cfgv.NoAdditionalKeys.remove_default` | دالة |
| `كفجف_نو_اديتيونال_مفاتيح_تشيك` | `cfgv.NoAdditionalKeys.check` | دالة |
| `كفجف_نوت` | `cfgv.Not` | دالة |
| `كفجف_نوت_ديسكريب_وبوسيت` | `cfgv.Not.describe_opposite` | دالة |
| `كفجف_نوت_ين` | `cfgv.NotIn` | دالة |
| `كفجف_نوت_ين_ديسكريب_وبوسيت` | `cfgv.NotIn.describe_opposite` | دالة |
| `كفجف_وارن_اديتيونال_مفاتيح` | `cfgv.WarnAdditionalKeys` | دالة |
| `كفجف_وارن_اديتيونال_مفاتيح_ابلي_افتراضي` | `cfgv.WarnAdditionalKeys.apply_default` | دالة |
| `كفجف_وارن_اديتيونال_مفاتيح_احذف_افتراضي` | `cfgv.WarnAdditionalKeys.remove_default` | دالة |
| `كفجف_وارن_اديتيونال_مفاتيح_تشيك` | `cfgv.WarnAdditionalKeys.check` | دالة |
| `كفجف_وبتيونال` | `cfgv.Optional` | دالة |
| `كفجف_وبتيونال_ابلي_افتراضي` | `cfgv.Optional.apply_default` | دالة |
| `كفجف_وبتيونال_احذف_افتراضي` | `cfgv.Optional.remove_default` | دالة |
| `كفجف_وبتيونال_تشيك` | `cfgv.Optional.check` | دالة |
| `كفجف_وبتيونال_ريكورس` | `cfgv.OptionalRecurse` | دالة |
| `كفجف_وبتيونال_ريكورس_ابلي_افتراضي` | `cfgv.OptionalRecurse.apply_default` | دالة |
| `كفجف_وبتيونال_ريكورس_احذف_افتراضي` | `cfgv.OptionalRecurse.remove_default` | دالة |
| `كفجف_وبتيونال_ريكورس_تشيك` | `cfgv.OptionalRecurse.check` | دالة |
| `كفجف_وبتيونال_نو_افتراضي` | `cfgv.OptionalNoDefault` | دالة |
| `كفجف_وبتيونال_نو_افتراضي_ابلي_افتراضي` | `cfgv.OptionalNoDefault.apply_default` | دالة |
| `كفجف_وبتيونال_نو_افتراضي_احذف_افتراضي` | `cfgv.OptionalNoDefault.remove_default` | دالة |
| `كفجف_وبتيونال_نو_افتراضي_تشيك` | `cfgv.OptionalNoDefault.check` | دالة |
| `كفجف_ين` | `cfgv.In` | دالة |
| `كفجف_ين_ديسكريب_وبوسيت` | `cfgv.In.describe_opposite` | دالة |
