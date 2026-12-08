"""مولّد تلقائياً — مكتبة gst لـ APL.

مكتبة gst للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gst، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GST_FUNCS = {
    "جست_افتح_ين_يديتور": "gst.open_in_editor",
    "جست_بارس_مدى": "gst.parse_range",
    "جست_باش": "gst.bash",
    "جست_تشيك_فاليد_ريف": "gst.check_valid_ref",
    "جست_تشيك_فاليد_مدى": "gst.check_valid_range",
    "جست_جلب_ملف_باسينام": "gst.get_file_basename",
    "جست_جيت_ستاتوس_تول": "gst.GitStatusTool",
    "جست_جيت_ستاتوس_تول_شغّل": "gst.GitStatusTool.run",
    "جست_جيت_ستاتوس_تول_شغّل_ويث_ارجس": "gst.GitStatusTool.run_with_args",
    "جست_كولورس": "gst.Colors",
    "جست_كولورس_كولوريز": "gst.Colors.colorize",
    "جست_ليس": "gst.Less",
    "جست_مين": "gst.main",
}

GST_CONSTS = {
    "جست_كولورس_BLUE": "gst.Colors.BLUE",
    "جست_كولورس_BOLD": "gst.Colors.BOLD",
    "جست_كولورس_CYAN": "gst.Colors.CYAN",
    "جست_كولورس_GREEN": "gst.Colors.GREEN",
    "جست_كولورس_OFF": "gst.Colors.OFF",
    "جست_كولورس_RED": "gst.Colors.RED",
    "جست_كولورس_RESET": "gst.Colors.RESET",
    "جست_كولورس_WHITE": "gst.Colors.WHITE",
    "جست_كولورس_اعكس": "gst.Colors.REVERSE",
    "جست_كولورس_بوربل": "gst.Colors.PURPLE",
    "جست_كولورس_يلو": "gst.Colors.YELLOW",
}

IMPORT_MODULES = ['gst']
IMPORT_CHECK = r"(?<![\w.])(?:gst)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GST_HELP = [
    "# gst - مكتبة gst للغة APL",
]

_GST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gst_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GST_CONSTS:
        return GST_CONSTS[word]
    if word in GST_FUNCS:
        return GST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GST_TOKEN.sub(_gst_replace, text)
