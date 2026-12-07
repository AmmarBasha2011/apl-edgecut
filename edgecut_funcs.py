"""مولّد تلقائياً — مكتبة edgecut لـ APL.

مكتبة edgecut للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية edgecut، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EDGECUT_FUNCS = {
    "يدجيكوت_أول_نال_نوع": "edgecut.first_nal_type",
    "يدجيكوت_بارس_وقت": "edgecut.parse_time",
    "يدجيكوت_بلان": "edgecut.plan",
    "يدجيكوت_بودي_تيمينج": "edgecut.body_timing",
    "يدجيكوت_بودي_كوماند": "edgecut.body_command",
    "يدجيكوت_بيتوين": "edgecut.between",
    "يدجيكوت_تس_اوتبوت": "edgecut.ts_output",
    "يدجيكوت_تشيك_ساورك_مسار": "edgecut.check_source_path",
    "يدجيكوت_تشيك_ورك_باثس": "edgecut.check_work_paths",
    "يدجيكوت_ثوانٍ": "edgecut.seconds",
    "يدجيكوت_شغّل_كويتلي": "edgecut.run_quietly",
    "يدجيكوت_فبروب": "edgecut.ffprobe",
    "يدجيكوت_فيريفي": "edgecut.verify",
    "يدجيكوت_كوت": "edgecut.cut",
    "يدجيكوت_كوت_فيليد": "edgecut.CutFailed",
    "يدجيكوت_كوت_كثير": "edgecut.cut_many",
    "يدجيكوت_موكس_كوماند": "edgecut.mux_command",
    "يدجيكوت_مين": "edgecut.main",
    "يدجيكوت_ونسوبورتيد": "edgecut.Unsupported",
    "يدجيكوت_يدج_ديليس": "edgecut.edge_delays",
    "يدجيكوت_يدج_كوماند": "edgecut.edge_command",
    "يدجيكوت_يكساكت_وقت": "edgecut.exact_time",
    "يدجيكوت_ينكودير_ارجس": "edgecut.encoder_args",
}

EDGECUT_CONSTS = {
    "يدجيكوت_TS_وفسيت": "edgecut.TS_OFFSET",
    "يدجيكوت_ينجين": "edgecut.ENGINE",
}

IMPORT_MODULES = ['edgecut']
IMPORT_CHECK = r"(?<![\w.])(?:edgecut)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EDGECUT_HELP = [
    "# edgecut - مكتبة edgecut للغة APL",
]

_EDGECUT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _edgecut_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EDGECUT_CONSTS:
        return EDGECUT_CONSTS[word]
    if word in EDGECUT_FUNCS:
        return EDGECUT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EDGECUT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EDGECUT_TOKEN.sub(_edgecut_replace, text)
