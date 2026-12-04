"""مولّد تلقائياً — مكتبة fuzzysearch لـ APL.

مكتبة fuzzysearch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fuzzysearch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUZZYSEARCH_FUNCS = {
    "فوزيسيرتش_تشوس_سيرتش_كلاس": "fuzzysearch.choose_search_class",
    "فوزيسيرتش_جد_نير_مطابقات": "fuzzysearch.find_near_matches",
    "فوزيسيرتش_جد_نير_مطابقات_ين_ملف": "fuzzysearch.find_near_matches_in_file",
    "فوزيسيرتش_جينيريك_سيرتش_جد_نير_مطابقات_جينيريك": "fuzzysearch.generic_search.find_near_matches_generic",
    "فوزيسيرتش_جينيريك_سيرتش_جد_نير_مطابقات_جينيريك_نجرامس": "fuzzysearch.generic_search.find_near_matches_generic_ngrams",
    "فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش": "fuzzysearch.generic_search.GenericSearch",
    "فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش_سيرتش": "fuzzysearch.generic_search.GenericSearch.search",
    "فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش_كانديدات": "fuzzysearch.generic_search.GenericSearchCandidate",
    "فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش_كونسوليدات_مطابقات": "fuzzysearch.generic_search.GenericSearch.consolidate_matches",
    "فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش_يكسترا_عناصر_فور_مقطّع_سيرتش": "fuzzysearch.generic_search.GenericSearch.extra_items_for_chunked_search",
    "فوزيسيرتش_جينيريك_سيرتش_يملك_نير_طابق_جينيريك_نجرامس": "fuzzysearch.generic_search.has_near_match_generic_ngrams",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_جد_نير_مطابقات_سوبستيتوتيونس": "fuzzysearch.substitutions_only.find_near_matches_substitutions",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_جد_نير_مطابقات_سوبستيتوتيونس_لب": "fuzzysearch.substitutions_only.find_near_matches_substitutions_lp",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_جد_نير_مطابقات_سوبستيتوتيونس_نجرامس": "fuzzysearch.substitutions_only.find_near_matches_substitutions_ngrams",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_سوبستيتوتيونس_فقط_سيرتش": "fuzzysearch.substitutions_only.SubstitutionsOnlySearch",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_سوبستيتوتيونس_فقط_سيرتش_سيرتش": "fuzzysearch.substitutions_only.SubstitutionsOnlySearch.search",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_سوبستيتوتيونس_فقط_سيرتش_يكسترا_عناصر_فور_مقطّع_سيرتش": "fuzzysearch.substitutions_only.SubstitutionsOnlySearch.extra_items_for_chunked_search",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_يملك_نير_طابق_سوبستيتوتيونس": "fuzzysearch.substitutions_only.has_near_match_substitutions",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_يملك_نير_طابق_سوبستيتوتيونس_لب": "fuzzysearch.substitutions_only.has_near_match_substitutions_lp",
    "فوزيسيرتش_سوبستيتوتيونس_فقط_يملك_نير_طابق_سوبستيتوتيونس_نجرامس": "fuzzysearch.substitutions_only.has_near_match_substitutions_ngrams",
    "فوزيسيرتش_سيرتش_يكساكت_سيرتش_يكساكت": "fuzzysearch.search_exact.search_exact",
    "فوزيسيرتش_سيرتش_يكساكت_يكساكت_سيرتش": "fuzzysearch.search_exact.ExactSearch",
    "فوزيسيرتش_سيرتش_يكساكت_يكساكت_سيرتش_سيرتش": "fuzzysearch.search_exact.ExactSearch.search",
    "فوزيسيرتش_سيرتش_يكساكت_يكساكت_سيرتش_يكسترا_عناصر_فور_مقطّع_سيرتش": "fuzzysearch.search_exact.ExactSearch.extra_items_for_chunked_search",
    "فوزيسيرتش_كومون_جلب_بيست_طابق_ين_جمّع": "fuzzysearch.common.get_best_match_in_group",
    "فوزيسيرتش_كومون_جمّع_مطابقات": "fuzzysearch.common.group_matches",
    "فوزيسيرتش_كومون_جمّع_من_مطابقات": "fuzzysearch.common.GroupOfMatches",
    "فوزيسيرتش_كومون_جمّع_من_مطابقات_أضف_طابق": "fuzzysearch.common.GroupOfMatches.add_match",
    "فوزيسيرتش_كومون_جمّع_من_مطابقات_هل_طابق_ين_جمّع": "fuzzysearch.common.GroupOfMatches.is_match_in_group",
    "فوزيسيرتش_كومون_طابق": "fuzzysearch.common.Match",
    "فوزيسيرتش_كومون_عدد_ديفيرينسيس_ويث_ماكسيموم": "fuzzysearch.common.count_differences_with_maximum",
    "فوزيسيرتش_كومون_فوزي_سيرتش_أساس": "fuzzysearch.common.FuzzySearchBase",
    "فوزيسيرتش_كومون_فوزي_سيرتش_أساس_سيرتش": "fuzzysearch.common.FuzzySearchBase.search",
    "فوزيسيرتش_كومون_فوزي_سيرتش_أساس_كونسوليدات_مطابقات": "fuzzysearch.common.FuzzySearchBase.consolidate_matches",
    "فوزيسيرتش_كومون_فوزي_سيرتش_أساس_يكسترا_عناصر_فور_مقطّع_سيرتش": "fuzzysearch.common.FuzzySearchBase.extra_items_for_chunked_search",
    "فوزيسيرتش_كومون_قيّد": "fuzzysearch.common.clamp",
    "فوزيسيرتش_كومون_كونسوليدات_وفيرلابينج_مطابقات": "fuzzysearch.common.consolidate_overlapping_matches",
    "فوزيسيرتش_كومون_ليفينشتين_سيرتش_بارامس": "fuzzysearch.common.LevenshteinSearchParams",
    "فوزيسيرتش_ليفينشتين_جد_نير_مطابقات_ليفينشتين": "fuzzysearch.levenshtein.find_near_matches_levenshtein",
    "فوزيسيرتش_ليفينشتين_جد_نير_مطابقات_ليفينشتين_لينير_بروجرامينج": "fuzzysearch.levenshtein.find_near_matches_levenshtein_linear_programming",
    "فوزيسيرتش_ليفينشتين_كانديدات": "fuzzysearch.levenshtein.Candidate",
    "فوزيسيرتش_ليفينشتين_ليفينشتين_سيرتش": "fuzzysearch.levenshtein.LevenshteinSearch",
    "فوزيسيرتش_ليفينشتين_ليفينشتين_سيرتش_سيرتش": "fuzzysearch.levenshtein.LevenshteinSearch.search",
    "فوزيسيرتش_ليفينشتين_ليفينشتين_سيرتش_كونسوليدات_مطابقات": "fuzzysearch.levenshtein.LevenshteinSearch.consolidate_matches",
    "فوزيسيرتش_ليفينشتين_ليفينشتين_سيرتش_يكسترا_عناصر_فور_مقطّع_سيرتش": "fuzzysearch.levenshtein.LevenshteinSearch.extra_items_for_chunked_search",
    "فوزيسيرتش_ليفينشتين_ماك_حرف_2_أول_سوبسيق_فهرس": "fuzzysearch.levenshtein.make_char2first_subseq_index",
    "فوزيسيرتش_ليفينشتين_نجرام_جد_نير_مطابقات_ليفينشتين_نجرامس": "fuzzysearch.levenshtein_ngram.find_near_matches_levenshtein_ngrams",
    "فوزيسيرتش_نو_ديليتيونس_جد_نير_مطابقات_نو_ديليتيونس_نجرامس": "fuzzysearch.no_deletions.find_near_matches_no_deletions_ngrams",
}

FUZZYSEARCH_CONSTS = {
}

IMPORT_MODULES = ['fuzzysearch', 'fuzzysearch.common', 'fuzzysearch.generic_search', 'fuzzysearch.levenshtein', 'fuzzysearch.levenshtein_ngram', 'fuzzysearch.no_deletions', 'fuzzysearch.search_exact', 'fuzzysearch.substitutions_only']
IMPORT_CHECK = r"(?<![\w.])(?:fuzzysearch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUZZYSEARCH_HELP = [
    "# fuzzysearch - مكتبة fuzzysearch للغة APL",
]

_FUZZYSEARCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fuzzysearch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUZZYSEARCH_CONSTS:
        return FUZZYSEARCH_CONSTS[word]
    if word in FUZZYSEARCH_FUNCS:
        return FUZZYSEARCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUZZYSEARCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUZZYSEARCH_TOKEN.sub(_fuzzysearch_replace, text)
