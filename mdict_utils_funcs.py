"""مولّد تلقائياً — مكتبة mdict_utils لـ APL.

مكتبة mdict_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdict_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MDICT_UTILS_FUNCS = {
    "مديكت_وتيلس_أساس_بور_سالسا_20_أضف_32": "mdict_utils.base.pureSalsa20.add32",
    "مديكت_وتيلس_أساس_بور_سالسا_20_ترونك_32": "mdict_utils.base.pureSalsa20.trunc32",
    "مديكت_وتيلس_أساس_بور_سالسا_20_روت_32": "mdict_utils.base.pureSalsa20.rot32",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20": "mdict_utils.base.pureSalsa20.Salsa20",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_جلب_كاونتير": "mdict_utils.base.pureSalsa20.Salsa20.getCounter",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_ديكريبت_بايتات": "mdict_utils.base.pureSalsa20.Salsa20.decryptBytes",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_ضبط_IV": "mdict_utils.base.pureSalsa20.Salsa20.setIV",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_ضبط_راوندس": "mdict_utils.base.pureSalsa20.Salsa20.setRounds",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_ضبط_كاونتير": "mdict_utils.base.pureSalsa20.Salsa20.setCounter",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_ضبط_مفتاح": "mdict_utils.base.pureSalsa20.Salsa20.setKey",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_ضبط_نونك": "mdict_utils.base.pureSalsa20.Salsa20.setNonce",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_وردتوبيت": "mdict_utils.base.pureSalsa20.salsa20_wordtobyte",
    "مديكت_وتيلس_أساس_بور_سالسا_20_سالسا_20_ينكريبت_بايتات": "mdict_utils.base.pureSalsa20.Salsa20.encryptBytes",
    "مديكت_وتيلس_أساس_ريبيمد_128_K": "mdict_utils.base.ripemd128.K",
    "مديكت_وتيلس_أساس_ريبيمد_128_أضف": "mdict_utils.base.ripemd128.add",
    "مديكت_وتيلس_أساس_ريبيمد_128_باداندسبليت": "mdict_utils.base.ripemd128.padandsplit",
    "مديكت_وتيلس_أساس_ريبيمد_128_رول": "mdict_utils.base.ripemd128.rol",
    "مديكت_وتيلس_أساس_ريبيمد_128_ريبيمد_128": "mdict_utils.base.ripemd128.ripemd128",
    "مديكت_وتيلس_أساس_ريبيمد_128_ف": "mdict_utils.base.ripemd128.f",
    "مديكت_وتيلس_أساس_ريبيمد_128_كب": "mdict_utils.base.ripemd128.Kp",
    "مديكت_وتيلس_أساس_ريبيمد_128_هيكستر": "mdict_utils.base.ripemd128.hexstr",
    "مديكت_وتيلس_أساس_ريدمديكت_MDD": "mdict_utils.base.readmdict.MDD",
    "مديكت_وتيلس_أساس_ريدمديكت_MDX": "mdict_utils.base.readmdict.MDX",
    "مديكت_وتيلس_أساس_ريدمديكت_M_قاموس": "mdict_utils.base.readmdict.MDict",
    "مديكت_وتيلس_أساس_ريدمديكت_M_قاموس_عناصر": "mdict_utils.base.readmdict.MDict.items",
    "مديكت_وتيلس_أساس_ريدمديكت_M_قاموس_مفاتيح": "mdict_utils.base.readmdict.MDict.keys",
    "مديكت_وتيلس_أساس_لزو_ديكومبريس": "mdict_utils.base.lzo.decompress",
    "مديكت_وتيلس_أساس_لزو_فليكس_بوفير": "mdict_utils.base.lzo.FlexBuffer",
    "مديكت_وتيلس_أساس_لزو_فليكس_بوفير_الوك": "mdict_utils.base.lzo.FlexBuffer.alloc",
    "مديكت_وتيلس_أساس_لزو_فليكس_بوفير_باك": "mdict_utils.base.lzo.FlexBuffer.pack",
    "مديكت_وتيلس_أساس_لزو_فليكس_بوفير_راوند_وب": "mdict_utils.base.lzo.FlexBuffer.roundUp",
    "مديكت_وتيلس_أساس_لزو_فليكس_بوفير_ريسيت": "mdict_utils.base.lzo.FlexBuffer.reset",
    "مديكت_وتيلس_أساس_لزو_فليكس_بوفير_ريكوير": "mdict_utils.base.lzo.FlexBuffer.require",
    "مديكت_وتيلس_أساس_وريتيمديكت_M_قاموس_وريتير": "mdict_utils.base.writemdict.MDictWriter",
    "مديكت_وتيلس_أساس_وريتيمديكت_M_قاموس_وريتير_اكتب": "mdict_utils.base.writemdict.MDictWriter.write",
    "مديكت_وتيلس_أساس_وريتيمديكت_باراميتير_خطأ": "mdict_utils.base.writemdict.ParameterError",
    "مديكت_وتيلس_أساس_وريتيمديكت_ينكريبت_مفتاح": "mdict_utils.base.writemdict.encrypt_key",
    "مديكت_وتيلس_تشتمل_كومباكت_HTML": "mdict_utils.chtml.CompactHTML",
    "مديكت_وتيلس_تشتمل_كومباكت_HTML_إلى_هتمل": "mdict_utils.chtml.CompactHTML.to_html",
    "مديكت_وتيلس_ريدير_جلب_ريكورد": "mdict_utils.reader.get_record",
    "مديكت_وتيلس_ريدير_جلب_ريكورد_ف_1_ف_2": "mdict_utils.reader.get_record_v1v2",
    "مديكت_وتيلس_ريدير_جلب_ريكورد_ف_3": "mdict_utils.reader.get_record_v3",
    "مديكت_وتيلس_ريدير_جلب_مفاتيح": "mdict_utils.reader.get_keys",
    "مديكت_وتيلس_ريدير_كويري": "mdict_utils.reader.query",
    "مديكت_وتيلس_ريدير_ميتا": "mdict_utils.reader.meta",
    "مديكت_وتيلس_ريدير_ونباك": "mdict_utils.reader.unpack",
    "مديكت_وتيلس_ريدير_ونباك_إلى_دب": "mdict_utils.reader.unpack_to_db",
    "مديكت_وتيلس_وتيلس_منقضي_تيمير": "mdict_utils.utils.ElapsedTimer",
    "مديكت_وتيلس_وتيلس_منقضي_تيمير_برينت_منقضي": "mdict_utils.utils.ElapsedTimer.print_elapsed",
    "مديكت_وتيلس_وريتير_M_قاموس_وريتير": "mdict_utils.writer.MDictWriter",
    "مديكت_وتيلس_وريتير_M_قاموس_وريتير_اكتب": "mdict_utils.writer.MDictWriter.write",
    "مديكت_وتيلس_وريتير_باك": "mdict_utils.writer.pack",
    "مديكت_وتيلس_وريتير_باك_مد_دب": "mdict_utils.writer.pack_mdd_db",
    "مديكت_وتيلس_وريتير_باك_مد_ملف": "mdict_utils.writer.pack_mdd_file",
    "مديكت_وتيلس_وريتير_باك_مدكس_تكست": "mdict_utils.writer.pack_mdx_txt",
    "مديكت_وتيلس_وريتير_باك_مدكس_تكست_2": "mdict_utils.writer.pack_mdx_txt2",
    "مديكت_وتيلس_وريتير_باك_مدكس_دب": "mdict_utils.writer.pack_mdx_db",
    "مديكت_وتيلس_وريتير_تكست_2_دب": "mdict_utils.writer.txt2db",
    "مديكت_وتيلس_وريتير_جلب_ريكورد_نول": "mdict_utils.writer.get_record_null",
    "مديكت_وتيلس_وريتير_دب_2_تكست": "mdict_utils.writer.db2txt",
}

MDICT_UTILS_CONSTS = {
    "مديكت_وتيلس_أساس_وريتيمديكت_HAVE_LZO": "mdict_utils.base.writemdict.HAVE_LZO",
}

IMPORT_MODULES = ['mdict_utils', 'mdict_utils.base.lzo', 'mdict_utils.base.pureSalsa20', 'mdict_utils.base.readmdict', 'mdict_utils.base.ripemd128', 'mdict_utils.base.writemdict', 'mdict_utils.chtml', 'mdict_utils.reader', 'mdict_utils.utils', 'mdict_utils.writer']
IMPORT_CHECK = r"(?<![\w.])(?:mdict_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MDICT_UTILS_HELP = [
    "# mdict_utils - مكتبة mdict_utils للغة APL",
]

_MDICT_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mdict_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MDICT_UTILS_CONSTS:
        return MDICT_UTILS_CONSTS[word]
    if word in MDICT_UTILS_FUNCS:
        return MDICT_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MDICT_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MDICT_UTILS_TOKEN.sub(_mdict_utils_replace, text)
