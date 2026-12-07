"""مولّد تلقائياً — مكتبة postal_codes_tools لـ APL.

مكتبة postal_codes_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية postal_codes_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POSTAL_CODES_TOOLS_FUNCS = {
    "بوستال_كوديس_تولس_بوستال_كوديس_جلب_بوستال_كود_ريجيكس": "postal_codes_tools.postal_codes.get_postal_code_regex",
    "بوستال_كوديس_تولس_بوستال_كوديس_جلب_كاونتريس_ويثاوت_بوستال_كود": "postal_codes_tools.postal_codes.get_countries_without_postal_code",
    "بوستال_كوديس_تولس_بوستال_كوديس_فيريفي_بوستال_كود_فورمات": "postal_codes_tools.postal_codes.verify_postal_code_format",
    "بوستال_كوديس_تولس_بوستال_كوديس_كاونتري_ويثاوت_بوستال_كود": "postal_codes_tools.postal_codes.country_without_postal_code",
    "بوستال_كوديس_تولس_بوستال_كوديس_يملك_بوستال_كود": "postal_codes_tools.postal_codes.has_postal_code",
    "بوستال_كوديس_تولس_مابيرس_تيريتوري_إلى_بارينت_مابير": "postal_codes_tools.mappers.territory_to_parent_mapper",
}

POSTAL_CODES_TOOLS_CONSTS = {
    "بوستال_كوديس_تولس_فورماتس_كونستانتس_افتراضي_REGEX": "postal_codes_tools.formats_constants.DEFAULT_REGEX",
}

IMPORT_MODULES = ['postal_codes_tools', 'postal_codes_tools.formats_constants', 'postal_codes_tools.mappers', 'postal_codes_tools.postal_codes']
IMPORT_CHECK = r"(?<![\w.])(?:postal_codes_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POSTAL_CODES_TOOLS_HELP = [
    "# postal_codes_tools - مكتبة postal_codes_tools للغة APL",
]

_POSTAL_CODES_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _postal_codes_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POSTAL_CODES_TOOLS_CONSTS:
        return POSTAL_CODES_TOOLS_CONSTS[word]
    if word in POSTAL_CODES_TOOLS_FUNCS:
        return POSTAL_CODES_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POSTAL_CODES_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POSTAL_CODES_TOOLS_TOKEN.sub(_postal_codes_tools_replace, text)
