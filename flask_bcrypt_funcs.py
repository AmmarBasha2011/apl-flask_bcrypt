"""مولّد تلقائياً — مكتبة flask_bcrypt لـ APL.

مكتبة flask_bcrypt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_bcrypt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_BCRYPT_FUNCS = {
    "فلاسك_بكريبت_بكريبت": "flask_bcrypt.Bcrypt",
    "فلاسك_بكريبت_بكريبت_تشيك_باسورد_هاش": "flask_bcrypt.Bcrypt.check_password_hash",
    "فلاسك_بكريبت_بكريبت_جينيرات_باسورد_هاش": "flask_bcrypt.Bcrypt.generate_password_hash",
    "فلاسك_بكريبت_بكريبت_ينيت_اب": "flask_bcrypt.Bcrypt.init_app",
    "فلاسك_بكريبت_تشيك_باسورد_هاش": "flask_bcrypt.check_password_hash",
    "فلاسك_بكريبت_جينيرات_باسورد_هاش": "flask_bcrypt.generate_password_hash",
}

FLASK_BCRYPT_CONSTS = {
}

IMPORT_MODULES = ['flask_bcrypt']
IMPORT_CHECK = r"(?<![\w.])(?:flask_bcrypt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_BCRYPT_HELP = [
    "# flask_bcrypt - مكتبة flask_bcrypt للغة APL",
]

_FLASK_BCRYPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_bcrypt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_BCRYPT_CONSTS:
        return FLASK_BCRYPT_CONSTS[word]
    if word in FLASK_BCRYPT_FUNCS:
        return FLASK_BCRYPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_BCRYPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_BCRYPT_TOKEN.sub(_flask_bcrypt_replace, text)
