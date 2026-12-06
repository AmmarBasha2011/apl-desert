"""مولّد تلقائياً — مكتبة desert لـ APL.

مكتبة desert للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية desert، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DESERT_FUNCS = {
    "ديسيرت_ستشيما": "desert.schema",
    "ديسيرت_ستشيما_كلاس": "desert.schema_class",
    "ديسيرت_فيلد": "desert.field",
    "ديسيرت_ميتاداتا": "desert.metadata",
    "ديسيرت_يب": "desert.ib",
    "ديسيرت_يكسيبتيونس_ديسيرت_استثناء": "desert.exceptions.DesertException",
    "ديسيرت_يكسيبتيونس_نوت_ان_اترس_كلاس_ور_داتاكلاس": "desert.exceptions.NotAnAttrsClassOrDataclass",
    "ديسيرت_يكسيبتيونس_ونكنون_نوع": "desert.exceptions.UnknownType",
}

DESERT_CONSTS = {
}

IMPORT_MODULES = ['desert', 'desert.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:desert)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DESERT_HELP = [
    "# desert - مكتبة desert للغة APL",
]

_DESERT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _desert_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DESERT_CONSTS:
        return DESERT_CONSTS[word]
    if word in DESERT_FUNCS:
        return DESERT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DESERT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DESERT_TOKEN.sub(_desert_replace, text)
