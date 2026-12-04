# مكتبة fuzzysearch للغة APL

مكتبة fuzzysearch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fuzzysearch`.

## التثبيت

```
عمار مكتبة تحميل fuzzysearch
```

أو من داخل مشروعك:

```apl
استورد fuzzysearch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fuzzysearch`، فلازم تكون متسطبة:

```
pip install fuzzysearch
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 48، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوزيسيرتش_تشوس_سيرتش_كلاس` | `fuzzysearch.choose_search_class` | دالة |
| `فوزيسيرتش_جد_نير_مطابقات` | `fuzzysearch.find_near_matches` | دالة |
| `فوزيسيرتش_جد_نير_مطابقات_ين_ملف` | `fuzzysearch.find_near_matches_in_file` | دالة |
| `فوزيسيرتش_جينيريك_سيرتش_جد_نير_مطابقات_جينيريك` | `fuzzysearch.generic_search.find_near_matches_generic` | دالة |
| `فوزيسيرتش_جينيريك_سيرتش_جد_نير_مطابقات_جينيريك_نجرامس` | `fuzzysearch.generic_search.find_near_matches_generic_ngrams` | دالة |
| `فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش` | `fuzzysearch.generic_search.GenericSearch` | دالة |
| `فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش_سيرتش` | `fuzzysearch.generic_search.GenericSearch.search` | دالة |
| `فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش_كانديدات` | `fuzzysearch.generic_search.GenericSearchCandidate` | دالة |
| `فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش_كونسوليدات_مطابقات` | `fuzzysearch.generic_search.GenericSearch.consolidate_matches` | دالة |
| `فوزيسيرتش_جينيريك_سيرتش_جينيريك_سيرتش_يكسترا_عناصر_فور_مقطّع_سيرتش` | `fuzzysearch.generic_search.GenericSearch.extra_items_for_chunked_search` | دالة |
| `فوزيسيرتش_جينيريك_سيرتش_يملك_نير_طابق_جينيريك_نجرامس` | `fuzzysearch.generic_search.has_near_match_generic_ngrams` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_جد_نير_مطابقات_سوبستيتوتيونس` | `fuzzysearch.substitutions_only.find_near_matches_substitutions` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_جد_نير_مطابقات_سوبستيتوتيونس_لب` | `fuzzysearch.substitutions_only.find_near_matches_substitutions_lp` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_جد_نير_مطابقات_سوبستيتوتيونس_نجرامس` | `fuzzysearch.substitutions_only.find_near_matches_substitutions_ngrams` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_سوبستيتوتيونس_فقط_سيرتش` | `fuzzysearch.substitutions_only.SubstitutionsOnlySearch` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_سوبستيتوتيونس_فقط_سيرتش_سيرتش` | `fuzzysearch.substitutions_only.SubstitutionsOnlySearch.search` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_سوبستيتوتيونس_فقط_سيرتش_يكسترا_عناصر_فور_مقطّع_سيرتش` | `fuzzysearch.substitutions_only.SubstitutionsOnlySearch.extra_items_for_chunked_search` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_يملك_نير_طابق_سوبستيتوتيونس` | `fuzzysearch.substitutions_only.has_near_match_substitutions` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_يملك_نير_طابق_سوبستيتوتيونس_لب` | `fuzzysearch.substitutions_only.has_near_match_substitutions_lp` | دالة |
| `فوزيسيرتش_سوبستيتوتيونس_فقط_يملك_نير_طابق_سوبستيتوتيونس_نجرامس` | `fuzzysearch.substitutions_only.has_near_match_substitutions_ngrams` | دالة |
| `فوزيسيرتش_سيرتش_يكساكت_سيرتش_يكساكت` | `fuzzysearch.search_exact.search_exact` | دالة |
| `فوزيسيرتش_سيرتش_يكساكت_يكساكت_سيرتش` | `fuzzysearch.search_exact.ExactSearch` | دالة |
| `فوزيسيرتش_سيرتش_يكساكت_يكساكت_سيرتش_سيرتش` | `fuzzysearch.search_exact.ExactSearch.search` | دالة |
| `فوزيسيرتش_سيرتش_يكساكت_يكساكت_سيرتش_يكسترا_عناصر_فور_مقطّع_سيرتش` | `fuzzysearch.search_exact.ExactSearch.extra_items_for_chunked_search` | دالة |
| `فوزيسيرتش_كومون_جلب_بيست_طابق_ين_جمّع` | `fuzzysearch.common.get_best_match_in_group` | دالة |
| `فوزيسيرتش_كومون_جمّع_مطابقات` | `fuzzysearch.common.group_matches` | دالة |
| `فوزيسيرتش_كومون_جمّع_من_مطابقات` | `fuzzysearch.common.GroupOfMatches` | دالة |
| `فوزيسيرتش_كومون_جمّع_من_مطابقات_أضف_طابق` | `fuzzysearch.common.GroupOfMatches.add_match` | دالة |
| `فوزيسيرتش_كومون_جمّع_من_مطابقات_هل_طابق_ين_جمّع` | `fuzzysearch.common.GroupOfMatches.is_match_in_group` | دالة |
| `فوزيسيرتش_كومون_طابق` | `fuzzysearch.common.Match` | دالة |
| `فوزيسيرتش_كومون_عدد_ديفيرينسيس_ويث_ماكسيموم` | `fuzzysearch.common.count_differences_with_maximum` | دالة |
| `فوزيسيرتش_كومون_فوزي_سيرتش_أساس` | `fuzzysearch.common.FuzzySearchBase` | دالة |
| `فوزيسيرتش_كومون_فوزي_سيرتش_أساس_سيرتش` | `fuzzysearch.common.FuzzySearchBase.search` | دالة |
| `فوزيسيرتش_كومون_فوزي_سيرتش_أساس_كونسوليدات_مطابقات` | `fuzzysearch.common.FuzzySearchBase.consolidate_matches` | دالة |
| `فوزيسيرتش_كومون_فوزي_سيرتش_أساس_يكسترا_عناصر_فور_مقطّع_سيرتش` | `fuzzysearch.common.FuzzySearchBase.extra_items_for_chunked_search` | دالة |
| `فوزيسيرتش_كومون_قيّد` | `fuzzysearch.common.clamp` | دالة |
| `فوزيسيرتش_كومون_كونسوليدات_وفيرلابينج_مطابقات` | `fuzzysearch.common.consolidate_overlapping_matches` | دالة |
| `فوزيسيرتش_كومون_ليفينشتين_سيرتش_بارامس` | `fuzzysearch.common.LevenshteinSearchParams` | دالة |
| `فوزيسيرتش_ليفينشتين_جد_نير_مطابقات_ليفينشتين` | `fuzzysearch.levenshtein.find_near_matches_levenshtein` | دالة |
| `فوزيسيرتش_ليفينشتين_جد_نير_مطابقات_ليفينشتين_لينير_بروجرامينج` | `fuzzysearch.levenshtein.find_near_matches_levenshtein_linear_programming` | دالة |
| `فوزيسيرتش_ليفينشتين_كانديدات` | `fuzzysearch.levenshtein.Candidate` | دالة |
| `فوزيسيرتش_ليفينشتين_ليفينشتين_سيرتش` | `fuzzysearch.levenshtein.LevenshteinSearch` | دالة |
| `فوزيسيرتش_ليفينشتين_ليفينشتين_سيرتش_سيرتش` | `fuzzysearch.levenshtein.LevenshteinSearch.search` | دالة |
| `فوزيسيرتش_ليفينشتين_ليفينشتين_سيرتش_كونسوليدات_مطابقات` | `fuzzysearch.levenshtein.LevenshteinSearch.consolidate_matches` | دالة |
| `فوزيسيرتش_ليفينشتين_ليفينشتين_سيرتش_يكسترا_عناصر_فور_مقطّع_سيرتش` | `fuzzysearch.levenshtein.LevenshteinSearch.extra_items_for_chunked_search` | دالة |
| `فوزيسيرتش_ليفينشتين_ماك_حرف_2_أول_سوبسيق_فهرس` | `fuzzysearch.levenshtein.make_char2first_subseq_index` | دالة |
| `فوزيسيرتش_ليفينشتين_نجرام_جد_نير_مطابقات_ليفينشتين_نجرامس` | `fuzzysearch.levenshtein_ngram.find_near_matches_levenshtein_ngrams` | دالة |
| `فوزيسيرتش_نو_ديليتيونس_جد_نير_مطابقات_نو_ديليتيونس_نجرامس` | `fuzzysearch.no_deletions.find_near_matches_no_deletions_ngrams` | دالة |
