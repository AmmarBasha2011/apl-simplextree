"""مولّد تلقائياً — مكتبة simplextree لـ APL.

مكتبة simplextree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simplextree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLEXTREE_FUNCS = {
    "سيمبليكستري_بريديكاتيس_هل_اري_كونفيرتيبل": "simplextree.predicates.is_array_convertible",
    "سيمبليكستري_بريديكاتيس_هل_بوينت_كلاود": "simplextree.predicates.is_point_cloud",
    "سيمبليكستري_بريديكاتيس_هل_بيرويس_ديستانسيس": "simplextree.predicates.is_pairwise_distances",
    "سيمبليكستري_بريديكاتيس_هل_ديست_ليك": "simplextree.predicates.is_dist_like",
    "سيمبليكستري_بريديكاتيس_هل_ديستانك_ماتريكس": "simplextree.predicates.is_distance_matrix",
    "سيمبليكستري_بريديكاتيس_هل_ريبيتابل": "simplextree.predicates.is_repeatable",
    "سيمبليكستري_كومبيناتوريال_رانك_إلى_كومب": "simplextree.combinatorial.rank_to_comb",
    "سيمبليكستري_كومبيناتوريال_سيمبليكس_غلاف": "simplextree.combinatorial.SimplexWrapper",
    "سيمبليكستري_كومبيناتوريال_ك_2_ليكس_رانك": "simplextree.combinatorial.c2_lex_rank",
    "سيمبليكستري_كومبيناتوريال_ك_2_ليكس_ونرانك": "simplextree.combinatorial.c2_lex_unrank",
    "سيمبليكستري_كومبيناتوريال_كومب_إلى_رانك": "simplextree.combinatorial.comb_to_rank",
    "سيمبليكستري_كومبيناتوريال_كومب_رانك_كوليكس": "simplextree.combinatorial.comb_rank_colex",
    "سيمبليكستري_كومبيناتوريال_كومب_رانك_ليكس": "simplextree.combinatorial.comb_rank_lex",
    "سيمبليكستري_كومبيناتوريال_كومب_ونرانك_كوليكس": "simplextree.combinatorial.comb_unrank_colex",
    "سيمبليكستري_كومبيناتوريال_كومب_ونرانك_ليكس": "simplextree.combinatorial.comb_unrank_lex",
    "سيمبليكستري_كومبيناتوريال_ينفيرس_تشوس": "simplextree.combinatorial.inverse_choose",
}

SIMPLEXTREE_CONSTS = {
}

IMPORT_MODULES = ['simplextree', 'simplextree.SimplexTree', 'simplextree.UnionFind', 'simplextree.combinatorial', 'simplextree.predicates']
IMPORT_CHECK = r"(?<![\w.])(?:simplextree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLEXTREE_HELP = [
    "# simplextree - مكتبة simplextree للغة APL",
]

_SIMPLEXTREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simplextree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLEXTREE_CONSTS:
        return SIMPLEXTREE_CONSTS[word]
    if word in SIMPLEXTREE_FUNCS:
        return SIMPLEXTREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLEXTREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLEXTREE_TOKEN.sub(_simplextree_replace, text)
