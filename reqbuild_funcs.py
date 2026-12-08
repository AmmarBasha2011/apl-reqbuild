"""مولّد تلقائياً — مكتبة reqbuild لـ APL.

مكتبة reqbuild للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reqbuild، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQBUILD_FUNCS = {
    "ريقبويلد_ريسولفير_ريسولف": "reqbuild.resolver.resolve",
    "ريقبويلد_ريسولفير_ريسولف_نتيجة": "reqbuild.resolver.ResolveResult",
    "ريقبويلد_سكانير_سكان": "reqbuild.scanner.scan",
    "ريقبويلد_سكانير_سكان_نتيجة": "reqbuild.scanner.ScanResult",
    "ريقبويلد_سكانير_يمبورت_ريكورد": "reqbuild.scanner.ImportRecord",
    "ريقبويلد_كلي_بويلد_بارسير": "reqbuild.cli.build_parser",
    "ريقبويلد_كلي_كمد_جينيرات": "reqbuild.cli.cmd_generate",
    "ريقبويلد_كلي_مين": "reqbuild.cli.main",
    "ريقبويلد_وريتير_اكتب_ملف": "reqbuild.writer.write_file",
    "ريقبويلد_وريتير_برينت_اوتبوت": "reqbuild.writer.print_output",
}

REQBUILD_CONSTS = {
    "ريقبويلد_ريسولفير_بيبريقس_مابينج_URL": "reqbuild.resolver.PIPREQS_MAPPING_URL",
}

IMPORT_MODULES = ['reqbuild', 'reqbuild.cli', 'reqbuild.resolver', 'reqbuild.scanner', 'reqbuild.writer']
IMPORT_CHECK = r"(?<![\w.])(?:reqbuild)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQBUILD_HELP = [
    "# reqbuild - مكتبة reqbuild للغة APL",
]

_REQBUILD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reqbuild_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQBUILD_CONSTS:
        return REQBUILD_CONSTS[word]
    if word in REQBUILD_FUNCS:
        return REQBUILD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQBUILD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQBUILD_TOKEN.sub(_reqbuild_replace, text)
