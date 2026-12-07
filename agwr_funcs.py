"""مولّد تلقائياً — مكتبة agwr لـ APL.

مكتبة agwr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agwr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGWR_FUNCS = {
    "اجور_فجور_CA_الجوريثم": "agwr.vgwr.CA_algorithm",
    "اجور_فجور_RAV_فونكتيون": "agwr.vgwr.RAV_function",
    "اجور_فجور_RV": "agwr.vgwr.RV",
    "اجور_فجور_VGWR": "agwr.vgwr.VGWR",
    "اجور_فجور_VGWR_بريديكت": "agwr.vgwr.VGWR.predict",
    "اجور_فجور_VGWR_جلب_لوكال_كويفيسينتس": "agwr.vgwr.VGWR.get_local_coefficients",
    "اجور_فجور_VGWR_سوماري": "agwr.vgwr.VGWR.summary",
    "اجور_فجور_VGWR_فيت": "agwr.vgwr.VGWR.fit",
    "اجور_فجور_بف_فونكتيون": "agwr.vgwr.bv_function",
    "اجور_فجور_بلوت_سباتيال_كويفيسينتس": "agwr.vgwr.plot_spatial_coefficients",
    "اجور_فجور_راف_فونكتيون": "agwr.vgwr.rav_function",
    "اجور_فجور_فجور_وبجيكتيف": "agwr.vgwr.vgwr_objective",
}

AGWR_CONSTS = {
}

IMPORT_MODULES = ['agwr', 'agwr.vgwr']
IMPORT_CHECK = r"(?<![\w.])(?:agwr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGWR_HELP = [
    "# agwr - مكتبة agwr للغة APL",
]

_AGWR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agwr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGWR_CONSTS:
        return AGWR_CONSTS[word]
    if word in AGWR_FUNCS:
        return AGWR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGWR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGWR_TOKEN.sub(_agwr_replace, text)
