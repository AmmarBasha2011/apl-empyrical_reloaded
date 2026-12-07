"""مولّد تلقائياً — مكتبة empyrical_reloaded لـ APL.

مكتبة empyrical للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية empyrical، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMPYRICAL_RELOADED_FUNCS = {
    "يمبيريكال_إحصاءات_أقصى_دراودون": "empyrical.stats.max_drawdown",
    "يمبيريكال_إحصاءات_اجريجات_ريتورنس": "empyrical.stats.aggregate_returns",
    "يمبيريكال_إحصاءات_الفا": "empyrical.stats.alpha",
    "يمبيريكال_إحصاءات_الفا_اليجنيد": "empyrical.stats.alpha_aligned",
    "يمبيريكال_إحصاءات_الفا_بيتا": "empyrical.stats.alpha_beta",
    "يمبيريكال_إحصاءات_الفا_بيتا_اليجنيد": "empyrical.stats.alpha_beta_aligned",
    "يمبيريكال_إحصاءات_انوال_ريتورن": "empyrical.stats.annual_return",
    "يمبيريكال_إحصاءات_انوال_فولاتيليتي": "empyrical.stats.annual_volatility",
    "يمبيريكال_إحصاءات_انواليزاتيون_عامل": "empyrical.stats.annualization_factor",
    "يمبيريكال_إحصاءات_باتينج_متوسط": "empyrical.stats.batting_average",
    "يمبيريكال_إحصاءات_بيتا": "empyrical.stats.beta",
    "يمبيريكال_إحصاءات_بيتا_اليجنيد": "empyrical.stats.beta_aligned",
    "يمبيريكال_إحصاءات_بيتا_فراجيليتي_هيوريستيك": "empyrical.stats.beta_fragility_heuristic",
    "يمبيريكال_إحصاءات_بيتا_فراجيليتي_هيوريستيك_اليجنيد": "empyrical.stats.beta_fragility_heuristic_aligned",
    "يمبيريكال_إحصاءات_جبد_ريسك_يستيماتيس": "empyrical.stats.gpd_risk_estimates",
    "يمبيريكال_إحصاءات_جبد_ريسك_يستيماتيس_اليجنيد": "empyrical.stats.gpd_risk_estimates_aligned",
    "يمبيريكال_إحصاءات_جبد_فار_كالكولاتور": "empyrical.stats.gpd_var_calculator",
    "يمبيريكال_إحصاءات_جبد_لوجليكيليهود": "empyrical.stats.gpd_loglikelihood",
    "يمبيريكال_إحصاءات_جبد_لوجليكيليهود_سكال_اند_شاب": "empyrical.stats.gpd_loglikelihood_scale_and_shape",
    "يمبيريكال_إحصاءات_جبد_لوجليكيليهود_سكال_اند_شاب_فاكتوري": "empyrical.stats.gpd_loglikelihood_scale_and_shape_factory",
    "يمبيريكال_إحصاءات_جبد_لوجليكيليهود_سكال_فقط": "empyrical.stats.gpd_loglikelihood_scale_only",
    "يمبيريكال_إحصاءات_جبد_لوجليكيليهود_سكال_فقط_فاكتوري": "empyrical.stats.gpd_loglikelihood_scale_only_factory",
    "يمبيريكال_إحصاءات_جبد_لوجليكيليهود_فاكتوري": "empyrical.stats.gpd_loglikelihood_factory",
    "يمبيريكال_إحصاءات_جبد_لوجليكيليهود_مينيميزير_اليجنيد": "empyrical.stats.gpd_loglikelihood_minimizer_aligned",
    "يمبيريكال_إحصاءات_جبد_يس_كالكولاتور": "empyrical.stats.gpd_es_calculator",
    "يمبيريكال_إحصاءات_دراودون_سيريس": "empyrical.stats.drawdown_series",
    "يمبيريكال_إحصاءات_دون_الفا_بيتا": "empyrical.stats.down_alpha_beta",
    "يمبيريكال_إحصاءات_دون_كابتور": "empyrical.stats.down_capture",
    "يمبيريكال_إحصاءات_دونسيد_ريسك": "empyrical.stats.downside_risk",
    "يمبيريكال_إحصاءات_ذيل_راتيو": "empyrical.stats.tail_ratio",
    "يمبيريكال_إحصاءات_رول_الفا_بيتا": "empyrical.stats.roll_alpha_beta",
    "يمبيريكال_إحصاءات_رول_دون_كابتور": "empyrical.stats.roll_down_capture",
    "يمبيريكال_إحصاءات_رول_دونسيز_ريسك": "empyrical.stats.roll_downsize_risk",
    "يمبيريكال_إحصاءات_رول_وب_دون_كابتور": "empyrical.stats.roll_up_down_capture",
    "يمبيريكال_إحصاءات_رول_وب_كابتور": "empyrical.stats.roll_up_capture",
    "يمبيريكال_إحصاءات_ستابيليتي_من_تيميسيريس": "empyrical.stats.stability_of_timeseries",
    "يمبيريكال_إحصاءات_سورتينو_راتيو": "empyrical.stats.sortino_ratio",
    "يمبيريكال_إحصاءات_سيمبل_ريتورنس": "empyrical.stats.simple_returns",
    "يمبيريكال_إحصاءات_شارب_راتيو": "empyrical.stats.sharpe_ratio",
    "يمبيريكال_إحصاءات_قيمة_عند_ريسك": "empyrical.stats.value_at_risk",
    "يمبيريكال_إحصاءات_كابتور": "empyrical.stats.capture",
    "يمبيريكال_إحصاءات_كاجر": "empyrical.stats.cagr",
    "يمبيريكال_إحصاءات_كالمار_راتيو": "empyrical.stats.calmar_ratio",
    "يمبيريكال_إحصاءات_كوم_ريتورنس": "empyrical.stats.cum_returns",
    "يمبيريكال_إحصاءات_كوم_ريتورنس_فينال": "empyrical.stats.cum_returns_final",
    "يمبيريكال_إحصاءات_كونديتيونال_قيمة_عند_ريسك": "empyrical.stats.conditional_value_at_risk",
    "يمبيريكال_إحصاءات_وب_الفا_بيتا": "empyrical.stats.up_alpha_beta",
    "يمبيريكال_إحصاءات_وب_دون_كابتور": "empyrical.stats.up_down_capture",
    "يمبيريكال_إحصاءات_وب_كابتور": "empyrical.stats.up_capture",
    "يمبيريكال_إحصاءات_وميجا_راتيو": "empyrical.stats.omega_ratio",
    "يمبيريكال_إحصاءات_يكسيس_شارب": "empyrical.stats.excess_sharpe",
    "يمبيريكال_ديبريكات_ديبريكاتيد": "empyrical.deprecate.deprecated",
    "يمبيريكال_وتيلس_افتراضي_ريتورنس_فونك": "empyrical.utils.default_returns_func",
    "يمبيريكال_وتيلس_بيانات_مسار": "empyrical.utils.data_path",
    "يمبيريكال_وتيلس_جلب_تريسوري_يلد": "empyrical.utils.get_treasury_yield",
    "يمبيريكال_وتيلس_جلب_ريتورنس_مخزّن": "empyrical.utils.get_returns_cached",
    "يمبيريكال_وتيلس_جلب_سيمبول_ريتورنس_فروم_ياهو": "empyrical.utils.get_symbol_returns_from_yahoo",
    "يمبيريكال_وتيلس_جلب_فاما_فرينتش": "empyrical.utils.get_fama_french",
    "يمبيريكال_وتيلس_جلب_وتك_تيميستامب": "empyrical.utils.get_utc_timestamp",
    "يمبيريكال_وتيلس_حمّل_بورتفوليو_ريسك_فاكتورس": "empyrical.utils.load_portfolio_risk_factors",
    "يمبيريكال_وتيلس_دون": "empyrical.utils.down",
    "يمبيريكال_وتيلس_ذاكرة_مؤقتة_دير": "empyrical.utils.cache_dir",
    "يمبيريكال_وتيلس_رول": "empyrical.utils.roll",
    "يمبيريكال_وتيلس_رولينج_نافذة": "empyrical.utils.rolling_window",
    "يمبيريكال_وتيلس_وب": "empyrical.utils.up",
    "يمبيريكال_وتيلس_ينسور_ديريكتوري": "empyrical.utils.ensure_directory",
}

EMPYRICAL_RELOADED_CONSTS = {
    "يمبيريكال_DAILY": "empyrical.DAILY",
    "يمبيريكال_إحصاءات_DAILY": "empyrical.stats.DAILY",
    "يمبيريكال_إحصاءات_ابروكس_BDAYS_PER_YEAR": "empyrical.stats.APPROX_BDAYS_PER_YEAR",
    "يمبيريكال_إحصاءات_كوارتيرلي": "empyrical.stats.QUARTERLY",
    "يمبيريكال_إحصاءات_مونثلي": "empyrical.stats.MONTHLY",
    "يمبيريكال_إحصاءات_ويكلي": "empyrical.stats.WEEKLY",
    "يمبيريكال_إحصاءات_يرلي": "empyrical.stats.YEARLY",
    "يمبيريكال_بيريودس_DAILY": "empyrical.periods.DAILY",
    "يمبيريكال_بيريودس_QTRS_PER_YEAR": "empyrical.periods.QTRS_PER_YEAR",
    "يمبيريكال_بيريودس_WEEKS_PER_YEAR": "empyrical.periods.WEEKS_PER_YEAR",
    "يمبيريكال_بيريودس_ابروكس_BDAYS_PER_MONTH": "empyrical.periods.APPROX_BDAYS_PER_MONTH",
    "يمبيريكال_بيريودس_ابروكس_BDAYS_PER_YEAR": "empyrical.periods.APPROX_BDAYS_PER_YEAR",
    "يمبيريكال_بيريودس_كوارتيرلي": "empyrical.periods.QUARTERLY",
    "يمبيريكال_بيريودس_مونثس_PER_YEAR": "empyrical.periods.MONTHS_PER_YEAR",
    "يمبيريكال_بيريودس_مونثلي": "empyrical.periods.MONTHLY",
    "يمبيريكال_بيريودس_ويكلي": "empyrical.periods.WEEKLY",
    "يمبيريكال_بيريودس_يرلي": "empyrical.periods.YEARLY",
    "يمبيريكال_كوارتيرلي": "empyrical.QUARTERLY",
    "يمبيريكال_مونثلي": "empyrical.MONTHLY",
    "يمبيريكال_ويكلي": "empyrical.WEEKLY",
    "يمبيريكال_يرلي": "empyrical.YEARLY",
}

IMPORT_MODULES = ['empyrical', 'empyrical.deprecate', 'empyrical.perf_attrib', 'empyrical.periods', 'empyrical.stats', 'empyrical.utils']
IMPORT_CHECK = r"(?<![\w.])(?:empyrical)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMPYRICAL_RELOADED_HELP = [
    "# empyrical_reloaded - مكتبة empyrical للغة APL",
]

_EMPYRICAL_RELOADED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _empyrical_reloaded_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMPYRICAL_RELOADED_CONSTS:
        return EMPYRICAL_RELOADED_CONSTS[word]
    if word in EMPYRICAL_RELOADED_FUNCS:
        return EMPYRICAL_RELOADED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMPYRICAL_RELOADED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMPYRICAL_RELOADED_TOKEN.sub(_empyrical_reloaded_replace, text)
