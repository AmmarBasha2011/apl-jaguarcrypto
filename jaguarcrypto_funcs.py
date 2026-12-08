"""مولّد تلقائياً — مكتبة jaguarcrypto لـ APL.

مكتبة jaguarcrypto للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jaguarcrypto، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JAGUARCRYPTO_FUNCS = {
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_إنشاء_ينكريبتيون_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.createEncryptionKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_اقرأ_ينكريبتيون_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.readEncryptionKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ديكريبت_ملف_ويث_افتراضي_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.decryptFileWithDefaultKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ديكريبت_ملف_ويث_جيفين_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.decryptFileWithGivenKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ديكريبت_ويث_افتراضي_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.decryptWithDefaultKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ديكريبت_ويث_جيفين_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.decryptWithGivenKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ضبط_افتراضي_ينكريبتيون_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.setDefaultEncryptionKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ينكريبت_ملف_ويث_افتراضي_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.encryptFileWithDefaultKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ينكريبت_ملف_ويث_جيفين_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.encryptFileWithGivenKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ينكريبت_ويث_افتراضي_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.encryptWithDefaultKey",
    "جاجواركريبتو_جاجوار_ينكريبتور_جاجوار_ينكريبتور_ينكريبت_ويث_جيفين_مفتاح": "jaguarcrypto.jaguarEncryptor.JaguarEncryptor.encryptWithGivenKey",
}

JAGUARCRYPTO_CONSTS = {
}

IMPORT_MODULES = ['jaguarcrypto', 'jaguarcrypto.jaguarEncryptor']
IMPORT_CHECK = r"(?<![\w.])(?:jaguarcrypto)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JAGUARCRYPTO_HELP = [
    "# jaguarcrypto - مكتبة jaguarcrypto للغة APL",
]

_JAGUARCRYPTO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jaguarcrypto_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JAGUARCRYPTO_CONSTS:
        return JAGUARCRYPTO_CONSTS[word]
    if word in JAGUARCRYPTO_FUNCS:
        return JAGUARCRYPTO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JAGUARCRYPTO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JAGUARCRYPTO_TOKEN.sub(_jaguarcrypto_replace, text)
