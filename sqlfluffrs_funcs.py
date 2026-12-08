"""مولّد تلقائياً — مكتبة sqlfluffrs لـ APL.

مكتبة sqlfluffrs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlfluffrs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLFLUFFRS_FUNCS = {
    "سقلفلوفرس_رس_SQL_ليكسير_خطأ": "sqlfluffrs.RsSQLLexerError",
    "سقلفلوفرس_رس_SQL_ليكسير_خطأ_إلى_قاموس": "sqlfluffrs.RsSQLLexerError.to_dict",
    "سقلفلوفرس_رس_SQL_ليكسير_خطأ_رول_اسم": "sqlfluffrs.RsSQLLexerError.rule_name",
    "سقلفلوفرس_رس_SQL_ليكسير_خطأ_رول_كود": "sqlfluffrs.RsSQLLexerError.rule_code",
    "سقلفلوفرس_رس_SQL_ليكسير_خطأ_ساورك_سيجناتور": "sqlfluffrs.RsSQLLexerError.source_signature",
    "سقلفلوفرس_رس_SQL_ليكسير_خطأ_وارنينج_يف_ين": "sqlfluffrs.RsSQLLexerError.warning_if_in",
    "سقلفلوفرس_رس_SQL_ليكسير_خطأ_يجنور_يف_ين": "sqlfluffrs.RsSQLLexerError.ignore_if_in",
    "سقلفلوفرس_رس_بارس_خطأ": "sqlfluffrs.RsParseError",
    "سقلفلوفرس_رس_بارسير": "sqlfluffrs.RsParser",
    "سقلفلوفرس_رس_بارسير_بارس_طابق_نتيجة_فروم_توكينس": "sqlfluffrs.RsParser.parse_match_result_from_tokens",
    "سقلفلوفرس_رس_بارسير_بارس_طابق_نتيجة_ويث_إحصاءات": "sqlfluffrs.RsParser.parse_match_result_with_stats",
    "سقلفلوفرس_رس_بارسير_بارس_طابق_نتيجة_ويث_جرامار_كاونتس": "sqlfluffrs.RsParser.parse_match_result_with_grammar_counts",
    "سقلفلوفرس_رس_بوسيتيون_ماركير": "sqlfluffrs.RsPositionMarker",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_إلى_ساورك_قاموس": "sqlfluffrs.RsPositionMarker.to_source_dict",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_إلى_ساورك_نص": "sqlfluffrs.RsPositionMarker.to_source_string",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_بدء_بوينت_ماركير": "sqlfluffrs.RsPositionMarker.start_point_marker",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_تيمبلاتيد_بوسيتيون": "sqlfluffrs.RsPositionMarker.templated_position",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_ساورك_بوسيتيون": "sqlfluffrs.RsPositionMarker.source_position",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_ساورك_نص": "sqlfluffrs.RsPositionMarker.source_str",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_فروم_بوينت": "sqlfluffrs.RsPositionMarker.from_point",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_فروم_بوينتس": "sqlfluffrs.RsPositionMarker.from_points",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_فروم_تشيلد_ماركيرس": "sqlfluffrs.RsPositionMarker.from_child_markers",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_نهاية_بوينت_ماركير": "sqlfluffrs.RsPositionMarker.end_point_marker",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_هل_بوينت": "sqlfluffrs.RsPositionMarker.is_point",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_هل_ليتيرال": "sqlfluffrs.RsPositionMarker.is_literal",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_وركينج_فيسوال_كولومن": "sqlfluffrs.RsPositionMarker.working_visual_column",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_وركينج_لوك_بعد": "sqlfluffrs.RsPositionMarker.working_loc_after",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_ويث_وركينج_بوسيتيون": "sqlfluffrs.RsPositionMarker.with_working_position",
    "سقلفلوفرس_رس_بوسيتيون_ماركير_ينفير_التالي_بوسيتيون": "sqlfluffrs.RsPositionMarker.infer_next_position",
    "سقلفلوفرس_رس_تري": "sqlfluffrs.RsTree",
    "سقلفلوفرس_رس_تري_نود_حسب_ويد": "sqlfluffrs.RsTree.node_by_uuid",
    "سقلفلوفرس_رس_توكين": "sqlfluffrs.RsToken",
    "سقلفلوفرس_رس_توكين_إلى_صف": "sqlfluffrs.RsToken.to_tuple",
    "سقلفلوفرس_رس_توكين_انسخ": "sqlfluffrs.RsToken.copy",
    "سقلفلوفرس_رس_توكين_تكرار_ونبارسابليس": "sqlfluffrs.RsToken.iter_unparsables",
    "سقلفلوفرس_رس_توكين_تيمبلات_بلاسيهولدير_فروم_شريحة": "sqlfluffrs.RsToken.template_placeholder_from_slice",
    "سقلفلوفرس_رس_توكين_جلب_بارينت": "sqlfluffrs.RsToken.get_parent",
    "سقلفلوفرس_رس_توكين_جلب_بدء_لوك": "sqlfluffrs.RsToken.get_start_loc",
    "سقلفلوفرس_رس_توكين_جلب_نهاية_لوك": "sqlfluffrs.RsToken.get_end_loc",
    "سقلفلوفرس_رس_توكين_جلب_نوع": "sqlfluffrs.RsToken.get_type",
    "سقلفلوفرس_رس_توكين_راو_تريميد": "sqlfluffrs.RsToken.raw_trimmed",
    "سقلفلوفرس_رس_توكين_ريكورسيف_كراول": "sqlfluffrs.RsToken.recursive_crawl",
    "سقلفلوفرس_رس_توكين_ريكورسيف_كراول_كل": "sqlfluffrs.RsToken.recursive_crawl_all",
    "سقلفلوفرس_رس_توكين_سترينجيفي": "sqlfluffrs.RsToken.stringify",
    "سقلفلوفرس_رس_توكين_ضبط_بارينت": "sqlfluffrs.RsToken.set_parent",
    "سقلفلوفرس_رس_توكين_عدد_سيجمينتس": "sqlfluffrs.RsToken.count_segments",
    "سقلفلوفرس_رس_توكين_كلاس_هل_نوع": "sqlfluffrs.RsToken.class_is_type",
    "سقلفلوفرس_رس_توكين_مسار_إلى": "sqlfluffrs.RsToken.path_to",
    "سقلفلوفرس_رس_توكين_هل_راو": "sqlfluffrs.RsToken.is_raw",
    "سقلفلوفرس_رس_توكين_هل_نوع": "sqlfluffrs.RsToken.is_type",
    "سقلفلوفرس_رس_توكين_يديت": "sqlfluffrs.RsToken.edit",
    "سقلفلوفرس_رس_توكين_ينفاليدات_كاتشيس": "sqlfluffrs.RsToken.invalidate_caches",
    "سقلفلوفرس_رس_تيمبلاتيد_ملف": "sqlfluffrs.RsTemplatedFile",
    "سقلفلوفرس_رس_تيمبلاتيد_ملف_جلب_سطر_بوس_من_حرف_بوس": "sqlfluffrs.RsTemplatedFile.get_line_pos_of_char_pos",
    "سقلفلوفرس_رس_تيمبلاتيد_ملف_ساورك_بوسيتيون_قاموس_فروم_شريحة": "sqlfluffrs.RsTemplatedFile.source_position_dict_from_slice",
    "سقلفلوفرس_رس_تيمبلاتيد_ملف_شريحة": "sqlfluffrs.RsTemplatedFileSlice",
    "سقلفلوفرس_رس_تيمبلاتيد_ملف_فروم_نص": "sqlfluffrs.RsTemplatedFile.from_string",
    "سقلفلوفرس_رس_تيمبلاتيد_ملف_هل_ساورك_شريحة_ليتيرال": "sqlfluffrs.RsTemplatedFile.is_source_slice_literal",
    "سقلفلوفرس_رس_راو_ملف_شريحة": "sqlfluffrs.RsRawFileSlice",
    "سقلفلوفرس_رس_راو_ملف_شريحة_ساورك_شريحة": "sqlfluffrs.RsRawFileSlice.source_slice",
    "سقلفلوفرس_رس_راو_ملف_شريحة_نهاية_ساورك_يدكس": "sqlfluffrs.RsRawFileSlice.end_source_idx",
    "سقلفلوفرس_رس_طابق_نتيجة": "sqlfluffrs.RsMatchResult",
    "سقلفلوفرس_رس_طابق_نتيجة_ابلي_اس_تري": "sqlfluffrs.RsMatchResult.apply_as_tree",
    "سقلفلوفرس_رس_طابق_نتيجة_هل_يمبتي": "sqlfluffrs.RsMatchResult.is_empty",
    "سقلفلوفرس_رس_كاس_فولد": "sqlfluffrs.RsCaseFold",
    "سقلفلوفرس_رس_كاس_فولد_لاشيء": "sqlfluffrs.RsCaseFold.none",
    "سقلفلوفرس_رس_كاس_فولد_لوير": "sqlfluffrs.RsCaseFold.lower",
    "سقلفلوفرس_رس_كاس_فولد_وبير": "sqlfluffrs.RsCaseFold.upper",
    "سقلفلوفرس_رس_ليكسير": "sqlfluffrs.RsLexer",
    "سقلفلوفرس_رس_نود": "sqlfluffrs.RsNode",
    "سقلفلوفرس_رس_نود_إلى_صف": "sqlfluffrs.RsNode.to_tuple",
    "سقلفلوفرس_رس_نود_اس_ريكورد": "sqlfluffrs.RsNode.as_record",
    "سقلفلوفرس_رس_نود_تشيلدرين": "sqlfluffrs.RsNode.children",
    "سقلفلوفرس_رس_نود_كلاس_أنواع": "sqlfluffrs.RsNode.class_types",
    "سقلفلوفرس_رس_نود_هل_كود": "sqlfluffrs.RsNode.is_code",
    "سقلفلوفرس_رس_نود_هل_يمبتي": "sqlfluffrs.RsNode.is_empty",
    "سقلفلوفرس_رس_نود_ينستانك_أنواع": "sqlfluffrs.RsNode.instance_types",
    "سقلفلوفرس_رس_هاندل": "sqlfluffrs.RsHandle",
    "سقلفلوفرس_رس_هاندل_بلوك_نوع": "sqlfluffrs.RsHandle.block_type",
    "سقلفلوفرس_رس_هاندل_بلوك_ويد": "sqlfluffrs.RsHandle.block_uuid",
    "سقلفلوفرس_رس_هاندل_تريم_بدء": "sqlfluffrs.RsHandle.trim_start",
    "سقلفلوفرس_رس_هاندل_تريم_تشارس": "sqlfluffrs.RsHandle.trim_chars",
    "سقلفلوفرس_رس_هاندل_جلب_بارينت": "sqlfluffrs.RsHandle.get_parent",
    "سقلفلوفرس_رس_هاندل_جلب_تشيلد": "sqlfluffrs.RsHandle.get_child",
    "سقلفلوفرس_رس_هاندل_جلب_تشيلدرين": "sqlfluffrs.RsHandle.get_children",
    "سقلفلوفرس_رس_هاندل_ديسيندانت_نوع_ضبط": "sqlfluffrs.RsHandle.descendant_type_set",
    "سقلفلوفرس_رس_هاندل_راو_سيجمينتس": "sqlfluffrs.RsHandle.raw_segments",
    "سقلفلوفرس_رس_هاندل_ريكورسيف_كراول": "sqlfluffrs.RsHandle.recursive_crawl",
    "سقلفلوفرس_رس_هاندل_ريكورسيف_كراول_كل": "sqlfluffrs.RsHandle.recursive_crawl_all",
    "سقلفلوفرس_رس_هاندل_كاسيفولد": "sqlfluffrs.RsHandle.casefold",
    "سقلفلوفرس_رس_هاندل_كلاس_أنواع": "sqlfluffrs.RsHandle.class_types",
    "سقلفلوفرس_رس_هاندل_كلاس_نوع": "sqlfluffrs.RsHandle.class_type",
    "سقلفلوفرس_رس_هاندل_كوتيد_قيمة": "sqlfluffrs.RsHandle.quoted_value",
    "سقلفلوفرس_رس_هاندل_مسار_إلى": "sqlfluffrs.RsHandle.path_to",
    "سقلفلوفرس_رس_هاندل_هل_راو": "sqlfluffrs.RsHandle.is_raw",
    "سقلفلوفرس_رس_هاندل_هل_نوع": "sqlfluffrs.RsHandle.is_type",
    "سقلفلوفرس_رس_هاندل_هل_يمبليسيت": "sqlfluffrs.RsHandle.is_implicit",
    "سقلفلوفرس_رس_هاندل_يسكاب_ريبلاسيمينتس": "sqlfluffrs.RsHandle.escape_replacements",
    "سقلفلوفرس_رس_هاندل_ينستانك_أنواع": "sqlfluffrs.RsHandle.instance_types",
    "سقلفلوفرس_سقلفلوفرس_ريفلو_تسلسل": "sqlfluffrs.sqlfluffrs.reflow_sequence",
    "سقلفلوفرس_سقلفلوفرس_كب_01_فيولاتيونس": "sqlfluffrs.sqlfluffrs.cp01_violations",
    "سقلفلوفرس_سقلفلوفرس_كب_03_فيولاتيونس": "sqlfluffrs.sqlfluffrs.cp03_violations",
    "سقلفلوفرس_سقلفلوفرس_كب_04_فيولاتيونس": "sqlfluffrs.sqlfluffrs.cp04_violations",
    "سقلفلوفرس_سقلفلوفرس_ينجين_بارس_باثس": "sqlfluffrs.sqlfluffrs.engine_parse_paths",
    "سقلفلوفرس_سقلفلوفرس_ينجين_ريندير_نص": "sqlfluffrs.sqlfluffrs.engine_render_string",
}

SQLFLUFFRS_CONSTS = {
    "سقلفلوفرس_سقلفلوفرس_ميسينج_REF_بريفيكس": "sqlfluffrs.sqlfluffrs.MISSING_REF_PREFIX",
    "سقلفلوفرس_ميسينج_REF_بريفيكس": "sqlfluffrs.MISSING_REF_PREFIX",
}

IMPORT_MODULES = ['sqlfluffrs', 'sqlfluffrs.sqlfluffrs']
IMPORT_CHECK = r"(?<![\w.])(?:sqlfluffrs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLFLUFFRS_HELP = [
    "# sqlfluffrs - مكتبة sqlfluffrs للغة APL",
]

_SQLFLUFFRS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlfluffrs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLFLUFFRS_CONSTS:
        return SQLFLUFFRS_CONSTS[word]
    if word in SQLFLUFFRS_FUNCS:
        return SQLFLUFFRS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLFLUFFRS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLFLUFFRS_TOKEN.sub(_sqlfluffrs_replace, text)
