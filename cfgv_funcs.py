"""مولّد تلقائياً — مكتبة cfgv لـ APL.

مكتبة cfgv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cfgv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CFGV_FUNCS = {
    "كفجف_ابلي_ديفاولتس": "cfgv.apply_defaults",
    "كفجف_احذف_ديفاولتس": "cfgv.remove_defaults",
    "كفجف_اري": "cfgv.Array",
    "كفجف_اري_ابلي_ديفاولتس": "cfgv.Array.apply_defaults",
    "كفجف_اري_احذف_ديفاولتس": "cfgv.Array.remove_defaults",
    "كفجف_اري_تشيك": "cfgv.Array.check",
    "كفجف_تشيك_أي": "cfgv.check_any",
    "كفجف_تشيك_اري": "cfgv.check_array",
    "كفجف_تشيك_اند": "cfgv.check_and",
    "كفجف_تشيك_ريجيكس": "cfgv.check_regex",
    "كفجف_تشيك_نوع": "cfgv.check_type",
    "كفجف_تشيك_واحد_من": "cfgv.check_one_of",
    "كفجف_حمّل_فروم_فيلينام": "cfgv.load_from_filename",
    "كفجف_ريريس_اس": "cfgv.reraise_as",
    "كفجف_ريكويريد": "cfgv.Required",
    "كفجف_ريكويريد_ابلي_افتراضي": "cfgv.Required.apply_default",
    "كفجف_ريكويريد_احذف_افتراضي": "cfgv.Required.remove_default",
    "كفجف_ريكويريد_تشيك": "cfgv.Required.check",
    "كفجف_ريكويريد_ريكورس": "cfgv.RequiredRecurse",
    "كفجف_ريكويريد_ريكورس_ابلي_افتراضي": "cfgv.RequiredRecurse.apply_default",
    "كفجف_ريكويريد_ريكورس_احذف_افتراضي": "cfgv.RequiredRecurse.remove_default",
    "كفجف_ريكويريد_ريكورس_تشيك": "cfgv.RequiredRecurse.check",
    "كفجف_طبّق": "cfgv.Map",
    "كفجف_طبّق_ابلي_ديفاولتس": "cfgv.Map.apply_defaults",
    "كفجف_طبّق_احذف_ديفاولتس": "cfgv.Map.remove_defaults",
    "كفجف_طبّق_تشيك": "cfgv.Map.check",
    "كفجف_فاليدات": "cfgv.validate",
    "كفجف_فاليدات_كونتيكست": "cfgv.validate_context",
    "كفجف_فاليداتيون_خطأ": "cfgv.ValidationError",
    "كفجف_كونديتيونال": "cfgv.Conditional",
    "كفجف_كونديتيونال_ابلي_افتراضي": "cfgv.Conditional.apply_default",
    "كفجف_كونديتيونال_احذف_افتراضي": "cfgv.Conditional.remove_default",
    "كفجف_كونديتيونال_تشيك": "cfgv.Conditional.check",
    "كفجف_كونديتيونال_ريكورس": "cfgv.ConditionalRecurse",
    "كفجف_كونديتيونال_ريكورس_ابلي_افتراضي": "cfgv.ConditionalRecurse.apply_default",
    "كفجف_كونديتيونال_ريكورس_احذف_افتراضي": "cfgv.ConditionalRecurse.remove_default",
    "كفجف_كونديتيونال_ريكورس_تشيك": "cfgv.ConditionalRecurse.check",
    "كفجف_كونديتيونال_وبتيونال": "cfgv.ConditionalOptional",
    "كفجف_كونديتيونال_وبتيونال_ابلي_افتراضي": "cfgv.ConditionalOptional.apply_default",
    "كفجف_كونديتيونال_وبتيونال_احذف_افتراضي": "cfgv.ConditionalOptional.remove_default",
    "كفجف_كونديتيونال_وبتيونال_تشيك": "cfgv.ConditionalOptional.check",
    "كفجف_مفتاح_قيمة_طبّق": "cfgv.KeyValueMap",
    "كفجف_مفتاح_قيمة_طبّق_ابلي_ديفاولتس": "cfgv.KeyValueMap.apply_defaults",
    "كفجف_مفتاح_قيمة_طبّق_احذف_ديفاولتس": "cfgv.KeyValueMap.remove_defaults",
    "كفجف_مفتاح_قيمة_طبّق_تشيك": "cfgv.KeyValueMap.check",
    "كفجف_نو_اديتيونال_مفاتيح": "cfgv.NoAdditionalKeys",
    "كفجف_نو_اديتيونال_مفاتيح_ابلي_افتراضي": "cfgv.NoAdditionalKeys.apply_default",
    "كفجف_نو_اديتيونال_مفاتيح_احذف_افتراضي": "cfgv.NoAdditionalKeys.remove_default",
    "كفجف_نو_اديتيونال_مفاتيح_تشيك": "cfgv.NoAdditionalKeys.check",
    "كفجف_نوت": "cfgv.Not",
    "كفجف_نوت_ديسكريب_وبوسيت": "cfgv.Not.describe_opposite",
    "كفجف_نوت_ين": "cfgv.NotIn",
    "كفجف_نوت_ين_ديسكريب_وبوسيت": "cfgv.NotIn.describe_opposite",
    "كفجف_وارن_اديتيونال_مفاتيح": "cfgv.WarnAdditionalKeys",
    "كفجف_وارن_اديتيونال_مفاتيح_ابلي_افتراضي": "cfgv.WarnAdditionalKeys.apply_default",
    "كفجف_وارن_اديتيونال_مفاتيح_احذف_افتراضي": "cfgv.WarnAdditionalKeys.remove_default",
    "كفجف_وارن_اديتيونال_مفاتيح_تشيك": "cfgv.WarnAdditionalKeys.check",
    "كفجف_وبتيونال": "cfgv.Optional",
    "كفجف_وبتيونال_ابلي_افتراضي": "cfgv.Optional.apply_default",
    "كفجف_وبتيونال_احذف_افتراضي": "cfgv.Optional.remove_default",
    "كفجف_وبتيونال_تشيك": "cfgv.Optional.check",
    "كفجف_وبتيونال_ريكورس": "cfgv.OptionalRecurse",
    "كفجف_وبتيونال_ريكورس_ابلي_افتراضي": "cfgv.OptionalRecurse.apply_default",
    "كفجف_وبتيونال_ريكورس_احذف_افتراضي": "cfgv.OptionalRecurse.remove_default",
    "كفجف_وبتيونال_ريكورس_تشيك": "cfgv.OptionalRecurse.check",
    "كفجف_وبتيونال_نو_افتراضي": "cfgv.OptionalNoDefault",
    "كفجف_وبتيونال_نو_افتراضي_ابلي_افتراضي": "cfgv.OptionalNoDefault.apply_default",
    "كفجف_وبتيونال_نو_افتراضي_احذف_افتراضي": "cfgv.OptionalNoDefault.remove_default",
    "كفجف_وبتيونال_نو_افتراضي_تشيك": "cfgv.OptionalNoDefault.check",
    "كفجف_ين": "cfgv.In",
    "كفجف_ين_ديسكريب_وبوسيت": "cfgv.In.describe_opposite",
}

CFGV_CONSTS = {
}

IMPORT_MODULES = ['cfgv']
IMPORT_CHECK = r"(?<![\w.])(?:cfgv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CFGV_HELP = [
    "# cfgv - مكتبة cfgv للغة APL",
]

_CFGV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cfgv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CFGV_CONSTS:
        return CFGV_CONSTS[word]
    if word in CFGV_FUNCS:
        return CFGV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CFGV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CFGV_TOKEN.sub(_cfgv_replace, text)
