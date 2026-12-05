"""مولّد تلقائياً — مكتبة datafusion_query_builder لـ APL.

مكتبة datafusion_query_builder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datafusion_query_builder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAFUSION_QUERY_BUILDER_FUNCS = {
    "داتافوسيون_كويري_بويلدير_رتّب_يكسبر": "datafusion_query_builder.SortExpr",
    "داتافوسيون_كويري_بويلدير_كويري": "datafusion_query_builder.Query",
    "داتافوسيون_كويري_بويلدير_كويري_إلى_سقل": "datafusion_query_builder.Query.to_sql",
    "داتافوسيون_كويري_بويلدير_كويري_اتحاد": "datafusion_query_builder.Query.union",
    "داتافوسيون_كويري_بويلدير_كويري_اتحاد_كل": "datafusion_query_builder.Query.union_all",
    "داتافوسيون_كويري_بويلدير_كويري_اربط": "datafusion_query_builder.Query.join",
    "داتافوسيون_كويري_بويلدير_كويري_بويلدير_خطأ": "datafusion_query_builder.QueryBuilderError",
    "داتافوسيون_كويري_بويلدير_كويري_جمّع_حسب": "datafusion_query_builder.Query.group_by",
    "داتافوسيون_كويري_بويلدير_كويري_حد": "datafusion_query_builder.Query.limit",
    "داتافوسيون_كويري_بويلدير_كويري_سكالار": "datafusion_query_builder.Query.scalar",
    "داتافوسيون_كويري_بويلدير_كويري_سيليكت": "datafusion_query_builder.Query.select",
    "داتافوسيون_كويري_بويلدير_كويري_صفّي": "datafusion_query_builder.Query.filter",
    "داتافوسيون_كويري_بويلدير_كويري_فاليدات": "datafusion_query_builder.Query.validate",
    "داتافوسيون_كويري_بويلدير_كويري_فروم": "datafusion_query_builder.Query.from_",
    "داتافوسيون_كويري_بويلدير_كويري_كروس_اربط": "datafusion_query_builder.Query.cross_join",
    "داتافوسيون_كويري_بويلدير_كويري_مميز": "datafusion_query_builder.Query.distinct",
    "داتافوسيون_كويري_بويلدير_كويري_هافينج": "datafusion_query_builder.Query.having",
    "داتافوسيون_كويري_بويلدير_كويري_وردير_حسب": "datafusion_query_builder.Query.order_by",
    "داتافوسيون_كويري_بويلدير_كويري_وفسيت": "datafusion_query_builder.Query.offset",
    "داتافوسيون_كويري_بويلدير_كويري_وهير": "datafusion_query_builder.Query.where_",
    "داتافوسيون_كويري_بويلدير_كويري_ويث_ريكورسيف_كت": "datafusion_query_builder.Query.with_recursive_cte",
    "داتافوسيون_كويري_بويلدير_كويري_ويث_كت": "datafusion_query_builder.Query.with_cte",
    "داتافوسيون_كويري_بويلدير_كويري_يكسيبت": "datafusion_query_builder.Query.except_",
    "داتافوسيون_كويري_بويلدير_كويري_ينتيرسيكت": "datafusion_query_builder.Query.intersect",
    "داتافوسيون_كويري_بويلدير_ونبارسابل_سقل_خطأ": "datafusion_query_builder.UnparsableSqlError",
    "داتافوسيون_كويري_بويلدير_يكسبر": "datafusion_query_builder.Expr",
    "داتافوسيون_كويري_بويلدير_يكسبر_اسك": "datafusion_query_builder.Expr.asc",
    "داتافوسيون_كويري_بويلدير_يكسبر_الياس": "datafusion_query_builder.Expr.alias",
    "داتافوسيون_كويري_بويلدير_يكسبر_بيتوين": "datafusion_query_builder.Expr.between",
    "داتافوسيون_كويري_بويلدير_يكسبر_ديسك": "datafusion_query_builder.Expr.desc",
    "داتافوسيون_كويري_بويلدير_يكسبر_صفّي": "datafusion_query_builder.Expr.filter",
    "داتافوسيون_كويري_بويلدير_يكسبر_كاست": "datafusion_query_builder.Expr.cast",
    "داتافوسيون_كويري_بويلدير_يكسبر_نوت_ين": "datafusion_query_builder.Expr.not_in",
    "داتافوسيون_كويري_بويلدير_يكسبر_هل_نوت_نول": "datafusion_query_builder.Expr.is_not_null",
    "داتافوسيون_كويري_بويلدير_يكسبر_هل_نول": "datafusion_query_builder.Expr.is_null",
    "داتافوسيون_كويري_بويلدير_يكسبر_هل_ين": "datafusion_query_builder.Expr.is_in",
    "داتافوسيون_كويري_بويلدير_يكسبر_وفير": "datafusion_query_builder.Expr.over",
    "داتافوسيون_كويري_بويلدير_يكسبر_يملك_أي_مفتاح": "datafusion_query_builder.Expr.has_any_key",
    "داتافوسيون_كويري_بويلدير_يكسبر_يملك_كل_مفاتيح": "datafusion_query_builder.Expr.has_all_keys",
    "داتافوسيون_كويري_بويلدير_يكسبر_يملك_مفتاح": "datafusion_query_builder.Expr.has_key",
}

DATAFUSION_QUERY_BUILDER_CONSTS = {
}

IMPORT_MODULES = ['datafusion_query_builder']
IMPORT_CHECK = r"(?<![\w.])(?:datafusion_query_builder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAFUSION_QUERY_BUILDER_HELP = [
    "# datafusion_query_builder - مكتبة datafusion_query_builder للغة APL",
]

_DATAFUSION_QUERY_BUILDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datafusion_query_builder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAFUSION_QUERY_BUILDER_CONSTS:
        return DATAFUSION_QUERY_BUILDER_CONSTS[word]
    if word in DATAFUSION_QUERY_BUILDER_FUNCS:
        return DATAFUSION_QUERY_BUILDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAFUSION_QUERY_BUILDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAFUSION_QUERY_BUILDER_TOKEN.sub(_datafusion_query_builder_replace, text)
