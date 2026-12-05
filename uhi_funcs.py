"""مولّد تلقائياً — مكتبة uhi لـ APL.

مكتبة uhi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uhi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UHI_FUNCS = {
    "وهي_تاج_ريبين": "uhi.tag.rebin",
    "وهي_تاج_عند": "uhi.tag.at",
    "وهي_تاج_لوك": "uhi.tag.loc",
    "وهي_تاج_لوكاتور": "uhi.tag.Locator",
    "وهي_تاج_وفيرفلو": "uhi.tag.Overflow",
    "وهي_تاج_ونديرفلو": "uhi.tag.Underflow",
    "وهي_تيبينج_بلوتابل_بلوتابل_اكسيس_جينيريك": "uhi.typing.plottable.PlottableAxisGeneric",
    "وهي_تيبينج_بلوتابل_بلوتابل_تريتس": "uhi.typing.plottable.PlottableTraits",
    "وهي_تيبينج_بلوتابل_بلوتابل_هيستوجرام": "uhi.typing.plottable.PlottableHistogram",
    "وهي_تيبينج_بلوتابل_بلوتابل_هيستوجرام_فاريانسيس": "uhi.typing.plottable.PlottableHistogram.variances",
    "وهي_تيبينج_بلوتابل_بلوتابل_هيستوجرام_قيم": "uhi.typing.plottable.PlottableHistogram.values",
    "وهي_تيبينج_بلوتابل_بلوتابل_هيستوجرام_كاونتس": "uhi.typing.plottable.PlottableHistogram.counts",
    "وهي_تيبينج_سيرياليزاتيون_أي_اكسيس_IR": "uhi.typing.serialization.AnyAxisIR",
    "وهي_تيبينج_سيرياليزاتيون_أي_ستوراج_IR": "uhi.typing.serialization.AnyStorageIR",
    "وهي_تيبينج_سيرياليزاتيون_أي_هيستوجرام_IR": "uhi.typing.serialization.AnyHistogramIR",
    "وهي_تيبينج_سيرياليزاتيون_إلى_UHI_هيستوجرام": "uhi.typing.serialization.ToUHIHistogram",
    "وهي_تيبينج_سيرياليزاتيون_بولين_اكسيس_IR": "uhi.typing.serialization.BooleanAxisIR",
    "وهي_تيبينج_سيرياليزاتيون_داوبل_ستوراج_IR": "uhi.typing.serialization.DoubleStorageIR",
    "وهي_تيبينج_سيرياليزاتيون_ريجولار_اكسيس_IR": "uhi.typing.serialization.RegularAxisIR",
    "وهي_تيبينج_سيرياليزاتيون_صحيح_ستوراج_IR": "uhi.typing.serialization.IntStorageIR",
    "وهي_تيبينج_سيرياليزاتيون_فاريابل_اكسيس_IR": "uhi.typing.serialization.VariableAxisIR",
    "وهي_تيبينج_سيرياليزاتيون_كاتيجوري_صحيح_اكسيس_IR": "uhi.typing.serialization.CategoryIntAxisIR",
    "وهي_تيبينج_سيرياليزاتيون_كاتيجوري_نص_اكسيس_IR": "uhi.typing.serialization.CategoryStrAxisIR",
    "وهي_تيبينج_سيرياليزاتيون_متوسط_ستوراج_IR": "uhi.typing.serialization.MeanStorageIR",
    "وهي_تيبينج_سيرياليزاتيون_هيستوجرام_IR": "uhi.typing.serialization.HistogramIR",
    "وهي_تيبينج_سيرياليزاتيون_ويغتيد_ستوراج_IR": "uhi.typing.serialization.WeightedStorageIR",
    "وهي_تيبينج_سيرياليزاتيون_ويغتيد_متوسط_ستوراج_IR": "uhi.typing.serialization.WeightedMeanStorageIR",
    "وهي_ستشيما_حمّل": "uhi.schema.load",
    "وهي_ستشيما_فاليدات": "uhi.schema.validate",
    "وهي_ستشيما_فاليدات_هيستوجرام": "uhi.schema.validate_histogram",
    "وهي_ستشيما_مين": "uhi.schema.main",
    "وهي_نومبي_بلوتابل_ROOT_اكسيس": "uhi.numpy_plottable.ROOTAxis",
    "وهي_نومبي_بلوتابل_ROOT_اكسيس_إنشاء": "uhi.numpy_plottable.ROOTAxis.create",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_بروفيل": "uhi.numpy_plottable.ROOTPlottableProfile",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_بروفيل_فاريانسيس": "uhi.numpy_plottable.ROOTPlottableProfile.variances",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_بروفيل_قيم": "uhi.numpy_plottable.ROOTPlottableProfile.values",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_بروفيل_كاونتس": "uhi.numpy_plottable.ROOTPlottableProfile.counts",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_هيست_أساس": "uhi.numpy_plottable.ROOTPlottableHistBase",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_هيستوجرام": "uhi.numpy_plottable.ROOTPlottableHistogram",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_هيستوجرام_فاريانسيس": "uhi.numpy_plottable.ROOTPlottableHistogram.variances",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_هيستوجرام_قيم": "uhi.numpy_plottable.ROOTPlottableHistogram.values",
    "وهي_نومبي_بلوتابل_ROOT_بلوتابل_هيستوجرام_كاونتس": "uhi.numpy_plottable.ROOTPlottableHistogram.counts",
    "وهي_نومبي_بلوتابل_تريتس": "uhi.numpy_plottable.Traits",
    "وهي_نومبي_بلوتابل_ديسكريت_ROOT_اكسيس": "uhi.numpy_plottable.DiscreteROOTAxis",
    "وهي_نومبي_بلوتابل_كونتينواوس_ROOT_اكسيس": "uhi.numpy_plottable.ContinuousROOTAxis",
    "وهي_نومبي_بلوتابل_كيند": "uhi.numpy_plottable.Kind",
    "وهي_نومبي_بلوتابل_نوم_بي_بلوتابل_اكسيس": "uhi.numpy_plottable.NumPyPlottableAxis",
    "وهي_نومبي_بلوتابل_نوم_بي_بلوتابل_هيستوجرام": "uhi.numpy_plottable.NumPyPlottableHistogram",
    "وهي_نومبي_بلوتابل_نوم_بي_بلوتابل_هيستوجرام_فاريانسيس": "uhi.numpy_plottable.NumPyPlottableHistogram.variances",
    "وهي_نومبي_بلوتابل_نوم_بي_بلوتابل_هيستوجرام_قيم": "uhi.numpy_plottable.NumPyPlottableHistogram.values",
    "وهي_نومبي_بلوتابل_نوم_بي_بلوتابل_هيستوجرام_كاونتس": "uhi.numpy_plottable.NumPyPlottableHistogram.counts",
    "وهي_نومبي_بلوتابل_ينسور_بلوتابل_هيستوجرام": "uhi.numpy_plottable.ensure_plottable_histogram",
    "وهي_يو_إلى_سبارس": "uhi.io.to_sparse",
    "وهي_يو_احذف_وريتير_معلومات": "uhi.io.remove_writer_info",
    "وهي_يو_اضمم_اقرأ": "uhi.io.zip.read",
    "وهي_يو_اضمم_اكتب": "uhi.io.zip.write",
    "وهي_يو_جسون_افتراضي": "uhi.io.json.default",
    "وهي_يو_جسون_وبجيكت_هوك": "uhi.io.json.object_hook",
    "وهي_يو_فروم_سبارس": "uhi.io.from_sparse",
    "وهي_يو_هدف_5_اقرأ": "uhi.io.hdf5.read",
    "وهي_يو_هدف_5_اكتب": "uhi.io.hdf5.write",
    "وهي_يو_وبس_أضف": "uhi.io.ops.add",
}

UHI_CONSTS = {
    "وهي_تاج_لوكاتور_NAME": "uhi.tag.Locator.NAME",
    "وهي_تاج_وفيرفلو_NAME": "uhi.tag.Overflow.NAME",
    "وهي_تاج_ونديرفلو_NAME": "uhi.tag.Underflow.NAME",
    "وهي_نومبي_بلوتابل_TYPE_تشيكينج": "uhi.numpy_plottable.TYPE_CHECKING",
    "وهي_نومبي_بلوتابل_كيند_COUNT": "uhi.numpy_plottable.Kind.COUNT",
    "وهي_نومبي_بلوتابل_كيند_MEAN": "uhi.numpy_plottable.Kind.MEAN",
}

IMPORT_MODULES = ['uhi', 'uhi.io', 'uhi.io.hdf5', 'uhi.io.json', 'uhi.io.ops', 'uhi.io.zip', 'uhi.numpy_plottable', 'uhi.schema', 'uhi.tag', 'uhi.typing.plottable', 'uhi.typing.serialization']
IMPORT_CHECK = r"(?<![\w.])(?:uhi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UHI_HELP = [
    "# uhi - مكتبة uhi للغة APL",
]

_UHI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uhi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UHI_CONSTS:
        return UHI_CONSTS[word]
    if word in UHI_FUNCS:
        return UHI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UHI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UHI_TOKEN.sub(_uhi_replace, text)
