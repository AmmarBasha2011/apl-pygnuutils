"""مولّد تلقائياً — مكتبة pygnuutils لـ APL.

مكتبة pygnuutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygnuutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGNUUTILS_FUNCS = {
    "بيجنوتيلس_باسينام_باسينام": "pygnuutils.basename.Basename",
    "بيجنوتيلس_باسينام_باسينام_ستوب": "pygnuutils.basename.BasenameStub",
    "بيجنوتيلس_باسينام_باسينام_ستوب_أساس_اسم": "pygnuutils.basename.BasenameStub.base_name",
    "بيجنوتيلس_باسينام_باسينام_ستوب_برينت": "pygnuutils.basename.BasenameStub.print",
    "بيجنوتيلس_باسينام_باسينام_شغّل": "pygnuutils.basename.Basename.run",
    "بيجنوتيلس_باسينك_أساس_2_لسبف_ديكود": "pygnuutils.basenc.base2_lsbf_decode",
    "بيجنوتيلس_باسينك_أساس_2_لسبف_ينكود": "pygnuutils.basenc.base2_lsbf_encode",
    "بيجنوتيلس_باسينك_أساس_2_مسبف_ديكود": "pygnuutils.basenc.base2_msbf_decode",
    "بيجنوتيلس_باسينك_أساس_2_مسبف_ينكود": "pygnuutils.basenc.base2_msbf_encode",
    "بيجنوتيلس_باسينك_أساس_64_ورل_ديكود": "pygnuutils.basenc.base64_url_decode",
    "بيجنوتيلس_باسينك_ب_32_هيكس_ديكود": "pygnuutils.basenc.b32hex_decode",
    "بيجنوتيلس_باسينك_ب_32_هيكس_ينكود": "pygnuutils.basenc.b32hex_encode",
    "بيجنوتيلس_باسينك_باسينك": "pygnuutils.basenc.Basenc",
    "بيجنوتيلس_باسينك_باسينك_إعداد": "pygnuutils.basenc.BasencConfig",
    "بيجنوتيلس_باسينك_باسينك_ستوب": "pygnuutils.basenc.BasencStub",
    "بيجنوتيلس_باسينك_باسينك_ستوب_أغلق": "pygnuutils.basenc.BasencStub.close",
    "بيجنوتيلس_باسينك_باسينك_ستوب_افتح": "pygnuutils.basenc.BasencStub.open",
    "بيجنوتيلس_باسينك_باسينك_شغّل": "pygnuutils.basenc.Basenc.run",
    "بيجنوتيلس_باسينك_جراوبير": "pygnuutils.basenc.grouper",
    "بيجنوتيلس_باسينك_ز_85_ديكود": "pygnuutils.basenc.z85_decode",
    "بيجنوتيلس_باسينك_ز_85_ينكود": "pygnuutils.basenc.z85_encode",
    "بيجنوتيلس_باسينك_ينكودينج": "pygnuutils.basenc.Encoding",
    "بيجنوتيلس_فيليفيركمب_طابق_سوفيكس": "pygnuutils.filevercmp.match_suffix",
    "بيجنوتيلس_فيليفيركمب_فيريفكمب": "pygnuutils.filevercmp.verrevcmp",
    "بيجنوتيلس_فيليفيركمب_فيليفيركمب": "pygnuutils.filevercmp.filevercmp",
    "بيجنوتيلس_فيليفيركمب_وردير": "pygnuutils.filevercmp.order",
    "بيجنوتيلس_لس_ديريفيرينك_سيملينك": "pygnuutils.ls.DereferenceSymlink",
    "بيجنوتيلس_لس_رتّب_نوع": "pygnuutils.ls.SortType",
    "بيجنوتيلس_لس_فورماتس": "pygnuutils.ls.Formats",
    "بيجنوتيلس_لس_لس": "pygnuutils.ls.Ls",
    "بيجنوتيلس_لس_لس_إعداد": "pygnuutils.ls.LsConfig",
    "بيجنوتيلس_لس_لس_إعداد_حمّل_وقت_ستيل": "pygnuutils.ls.LsConfig.load_time_style",
    "بيجنوتيلس_لس_لس_إعداد_فروم_كلي_بارامس": "pygnuutils.ls.LsConfig.from_cli_params",
    "بيجنوتيلس_لس_لس_ستوب": "pygnuutils.ls.LsStub",
    "بيجنوتيلس_لس_لس_ستوب_ابسباث": "pygnuutils.ls.LsStub.abspath",
    "بيجنوتيلس_لس_لس_ستوب_اربط": "pygnuutils.ls.LsStub.join",
    "بيجنوتيلس_لس_لس_ستوب_باسينام": "pygnuutils.ls.LsStub.basename",
    "بيجنوتيلس_لس_لس_ستوب_برينت": "pygnuutils.ls.LsStub.print",
    "بيجنوتيلس_لس_لس_ستوب_جلب_تي_ويدث": "pygnuutils.ls.LsStub.get_tty_width",
    "بيجنوتيلس_لس_لس_ستوب_جيتجراوب": "pygnuutils.ls.LsStub.getgroup",
    "بيجنوتيلس_لس_لس_ستوب_جيتوسير": "pygnuutils.ls.LsStub.getuser",
    "بيجنوتيلس_لس_لس_ستوب_جيتينف": "pygnuutils.ls.LsStub.getenv",
    "بيجنوتيلس_لس_لس_ستوب_حالة": "pygnuutils.ls.LsStub.stat",
    "بيجنوتيلس_لس_لس_ستوب_ديرنام": "pygnuutils.ls.LsStub.dirname",
    "بيجنوتيلس_لس_لس_ستوب_ريدلينك": "pygnuutils.ls.LsStub.readlink",
    "بيجنوتيلس_لس_لس_ستوب_ست_نبلوكس": "pygnuutils.ls.LsStub.st_nblocks",
    "بيجنوتيلس_لس_لس_ستوب_سيتلوكال": "pygnuutils.ls.LsStub.setlocale",
    "بيجنوتيلس_لس_لس_ستوب_سيستيم": "pygnuutils.ls.LsStub.system",
    "بيجنوتيلس_لس_لس_ستوب_ليستدير": "pygnuutils.ls.LsStub.listdir",
    "بيجنوتيلس_لس_لس_ستوب_ماجور": "pygnuutils.ls.LsStub.major",
    "بيجنوتيلس_لس_لس_ستوب_مينور": "pygnuutils.ls.LsStub.minor",
    "بيجنوتيلس_لس_لس_ستوب_نو": "pygnuutils.ls.LsStub.now",
    "بيجنوتيلس_لس_لس_ستوب_يسابس": "pygnuutils.ls.LsStub.isabs",
    "بيجنوتيلس_لس_لس_ستوب_يساتي": "pygnuutils.ls.LsStub.isatty",
    "بيجنوتيلس_لس_لس_شغّل": "pygnuutils.ls.Ls.run",
    "بيجنوتيلس_لس_ملف_معلومات": "pygnuutils.ls.FileInfo",
    "بيجنوتيلس_لس_ملف_معلومات_هل_ديريكتوري": "pygnuutils.ls.FileInfo.is_directory",
    "بيجنوتيلس_لس_ملف_معلومات_هل_لينكيد_ديريكتوري": "pygnuutils.ls.FileInfo.is_linked_directory",
    "بيجنوتيلس_لس_ملف_نوع": "pygnuutils.ls.FileType",
    "بيجنوتيلس_لس_ملف_نوع_فروم_ست_نمط": "pygnuutils.ls.FileType.from_st_mode",
    "بيجنوتيلس_لس_وقت_ستيل": "pygnuutils.ls.TimeStyle",
    "بيجنوتيلس_لس_وقت_نوع": "pygnuutils.ls.TimeType",
    "بيجنوتيلس_لس_وهين_نوع": "pygnuutils.ls.WhenType",
    "بيجنوتيلس_لس_يجنور_نمط": "pygnuutils.ls.IgnoreMode",
    "بيجنوتيلس_لس_ينديكاتور_ستيل": "pygnuutils.ls.IndicatorStyle",
    "بيجنوتيلس_هومان_ريدابل_بارس_سبيكس": "pygnuutils.human_readable.parse_specs",
    "بيجنوتيلس_هومان_ريدابل_حجم_فروم_صحيح": "pygnuutils.human_readable.size_from_int",
    "بيجنوتيلس_هومان_ريدابل_حجم_فروم_عشري": "pygnuutils.human_readable.size_from_float",
    "بيجنوتيلس_هومان_ريدابل_هومان_ريدابل": "pygnuutils.human_readable.human_readable",
    "بيجنوتيلس_هومان_ريدابل_هومان_ريدابل_خيار": "pygnuutils.human_readable.HumanReadableOption",
    "بيجنوتيلس_هومان_ريدابل_هومان_ريدابل_خيار_هل_سيلينج": "pygnuutils.human_readable.HumanReadableOption.is_ceiling",
    "بيجنوتيلس_يس_يس": "pygnuutils.yes.Yes",
    "بيجنوتيلس_يس_يس_ستوب": "pygnuutils.yes.YesStub",
    "بيجنوتيلس_يس_يس_ستوب_برينت": "pygnuutils.yes.YesStub.print",
    "بيجنوتيلس_يس_يس_شغّل": "pygnuutils.yes.Yes.run",
    "بيجنوتيلس_يكسيبتيونس_باسينك_ديكود_خطأ": "pygnuutils.exceptions.BasencDecodeError",
    "بيجنوتيلس_يكسيبتيونس_بيجنوتيلس_استثناء": "pygnuutils.exceptions.PygnuutilsException",
}

PYGNUUTILS_CONSTS = {
    "بيجنوتيلس_باسينك_BASE2_VALID": "pygnuutils.basenc.BASE2_VALID",
    "بيجنوتيلس_باسينك_Z85_VALID": "pygnuutils.basenc.Z85_VALID",
    "بيجنوتيلس_باسينك_Z85_ديكود_ترجمة": "pygnuutils.basenc.Z85_DECODE_TRANSLATION",
    "بيجنوتيلس_باسينك_Z85_ينكود_ترجمة": "pygnuutils.basenc.Z85_ENCODE_TRANSLATION",
    "بيجنوتيلس_باسينك_باسي16_VALID": "pygnuutils.basenc.BASE16_VALID",
    "بيجنوتيلس_باسينك_باسي32_HEX_VALID": "pygnuutils.basenc.BASE32_HEX_VALID",
    "بيجنوتيلس_باسينك_باسي32_HEX_ديكود_ترجمة": "pygnuutils.basenc.BASE32_HEX_DECODE_TRANSLATION",
    "بيجنوتيلس_باسينك_باسي32_HEX_ينكود_ترجمة": "pygnuutils.basenc.BASE32_HEX_ENCODE_TRANSLATION",
    "بيجنوتيلس_باسينك_باسي32_VALID": "pygnuutils.basenc.BASE32_VALID",
    "بيجنوتيلس_باسينك_باسي64_URL_VALID": "pygnuutils.basenc.BASE64_URL_VALID",
    "بيجنوتيلس_باسينك_باسي64_URL_ديكود_ترجمة": "pygnuutils.basenc.BASE64_URL_DECODE_TRANSLATION",
    "بيجنوتيلس_باسينك_باسي64_VALID": "pygnuutils.basenc.BASE64_VALID",
    "بيجنوتيلس_باسينك_باسينك_DEC_بلوكسيز": "pygnuutils.basenc.Basenc.DEC_BLOCKSIZE",
    "بيجنوتيلس_باسينك_باسينك_ENC_بلوكسيز": "pygnuutils.basenc.Basenc.ENC_BLOCKSIZE",
    "بيجنوتيلس_لس_MIN_كولومن_WIDTH": "pygnuutils.ls.MIN_COLUMN_WIDTH",
    "بيجنوتيلس_لس_S_IXGRP": "pygnuutils.ls.S_IXGRP",
    "بيجنوتيلس_لس_S_IXOTH": "pygnuutils.ls.S_IXOTH",
    "بيجنوتيلس_لس_S_IXUSR": "pygnuutils.ls.S_IXUSR",
}

IMPORT_MODULES = ['pygnuutils', 'pygnuutils.basename', 'pygnuutils.basenc', 'pygnuutils.exceptions', 'pygnuutils.filevercmp', 'pygnuutils.human_readable', 'pygnuutils.ls', 'pygnuutils.yes']
IMPORT_CHECK = r"(?<![\w.])(?:pygnuutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGNUUTILS_HELP = [
    "# pygnuutils - مكتبة pygnuutils للغة APL",
]

_PYGNUUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygnuutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGNUUTILS_CONSTS:
        return PYGNUUTILS_CONSTS[word]
    if word in PYGNUUTILS_FUNCS:
        return PYGNUUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGNUUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGNUUTILS_TOKEN.sub(_pygnuutils_replace, text)
