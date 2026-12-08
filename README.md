# مكتبة sqlfluffrs للغة APL

مكتبة sqlfluffrs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sqlfluffrs`.

## التثبيت

```
عمار مكتبة تحميل sqlfluffrs
```

أو من داخل مشروعك:

```apl
استورد sqlfluffrs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sqlfluffrs`، فلازم تكون متسطبة:

```
pip install sqlfluffrs
```

## الكلمات اللي بتضيفها

**107 عنصراً عربياً** (الدوال: 105، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقلفلوفرس_رس_SQL_ليكسير_خطأ` | `sqlfluffrs.RsSQLLexerError` | دالة |
| `سقلفلوفرس_رس_SQL_ليكسير_خطأ_إلى_قاموس` | `sqlfluffrs.RsSQLLexerError.to_dict` | دالة |
| `سقلفلوفرس_رس_SQL_ليكسير_خطأ_رول_اسم` | `sqlfluffrs.RsSQLLexerError.rule_name` | دالة |
| `سقلفلوفرس_رس_SQL_ليكسير_خطأ_رول_كود` | `sqlfluffrs.RsSQLLexerError.rule_code` | دالة |
| `سقلفلوفرس_رس_SQL_ليكسير_خطأ_ساورك_سيجناتور` | `sqlfluffrs.RsSQLLexerError.source_signature` | دالة |
| `سقلفلوفرس_رس_SQL_ليكسير_خطأ_وارنينج_يف_ين` | `sqlfluffrs.RsSQLLexerError.warning_if_in` | دالة |
| `سقلفلوفرس_رس_SQL_ليكسير_خطأ_يجنور_يف_ين` | `sqlfluffrs.RsSQLLexerError.ignore_if_in` | دالة |
| `سقلفلوفرس_رس_بارس_خطأ` | `sqlfluffrs.RsParseError` | دالة |
| `سقلفلوفرس_رس_بارسير` | `sqlfluffrs.RsParser` | دالة |
| `سقلفلوفرس_رس_بارسير_بارس_طابق_نتيجة_فروم_توكينس` | `sqlfluffrs.RsParser.parse_match_result_from_tokens` | دالة |
| `سقلفلوفرس_رس_بارسير_بارس_طابق_نتيجة_ويث_إحصاءات` | `sqlfluffrs.RsParser.parse_match_result_with_stats` | دالة |
| `سقلفلوفرس_رس_بارسير_بارس_طابق_نتيجة_ويث_جرامار_كاونتس` | `sqlfluffrs.RsParser.parse_match_result_with_grammar_counts` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير` | `sqlfluffrs.RsPositionMarker` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_إلى_ساورك_قاموس` | `sqlfluffrs.RsPositionMarker.to_source_dict` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_إلى_ساورك_نص` | `sqlfluffrs.RsPositionMarker.to_source_string` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_بدء_بوينت_ماركير` | `sqlfluffrs.RsPositionMarker.start_point_marker` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_تيمبلاتيد_بوسيتيون` | `sqlfluffrs.RsPositionMarker.templated_position` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_ساورك_بوسيتيون` | `sqlfluffrs.RsPositionMarker.source_position` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_ساورك_نص` | `sqlfluffrs.RsPositionMarker.source_str` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_فروم_بوينت` | `sqlfluffrs.RsPositionMarker.from_point` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_فروم_بوينتس` | `sqlfluffrs.RsPositionMarker.from_points` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_فروم_تشيلد_ماركيرس` | `sqlfluffrs.RsPositionMarker.from_child_markers` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_نهاية_بوينت_ماركير` | `sqlfluffrs.RsPositionMarker.end_point_marker` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_هل_بوينت` | `sqlfluffrs.RsPositionMarker.is_point` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_هل_ليتيرال` | `sqlfluffrs.RsPositionMarker.is_literal` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_وركينج_فيسوال_كولومن` | `sqlfluffrs.RsPositionMarker.working_visual_column` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_وركينج_لوك_بعد` | `sqlfluffrs.RsPositionMarker.working_loc_after` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_ويث_وركينج_بوسيتيون` | `sqlfluffrs.RsPositionMarker.with_working_position` | دالة |
| `سقلفلوفرس_رس_بوسيتيون_ماركير_ينفير_التالي_بوسيتيون` | `sqlfluffrs.RsPositionMarker.infer_next_position` | دالة |
| `سقلفلوفرس_رس_تري` | `sqlfluffrs.RsTree` | دالة |
| `سقلفلوفرس_رس_تري_نود_حسب_ويد` | `sqlfluffrs.RsTree.node_by_uuid` | دالة |
| `سقلفلوفرس_رس_توكين` | `sqlfluffrs.RsToken` | دالة |
| `سقلفلوفرس_رس_توكين_إلى_صف` | `sqlfluffrs.RsToken.to_tuple` | دالة |
| `سقلفلوفرس_رس_توكين_انسخ` | `sqlfluffrs.RsToken.copy` | دالة |
| `سقلفلوفرس_رس_توكين_تكرار_ونبارسابليس` | `sqlfluffrs.RsToken.iter_unparsables` | دالة |
| `سقلفلوفرس_رس_توكين_تيمبلات_بلاسيهولدير_فروم_شريحة` | `sqlfluffrs.RsToken.template_placeholder_from_slice` | دالة |
| `سقلفلوفرس_رس_توكين_جلب_بارينت` | `sqlfluffrs.RsToken.get_parent` | دالة |
| `سقلفلوفرس_رس_توكين_جلب_بدء_لوك` | `sqlfluffrs.RsToken.get_start_loc` | دالة |
| `سقلفلوفرس_رس_توكين_جلب_نهاية_لوك` | `sqlfluffrs.RsToken.get_end_loc` | دالة |
| `سقلفلوفرس_رس_توكين_جلب_نوع` | `sqlfluffrs.RsToken.get_type` | دالة |
| `سقلفلوفرس_رس_توكين_راو_تريميد` | `sqlfluffrs.RsToken.raw_trimmed` | دالة |
| `سقلفلوفرس_رس_توكين_ريكورسيف_كراول` | `sqlfluffrs.RsToken.recursive_crawl` | دالة |
| `سقلفلوفرس_رس_توكين_ريكورسيف_كراول_كل` | `sqlfluffrs.RsToken.recursive_crawl_all` | دالة |
| `سقلفلوفرس_رس_توكين_سترينجيفي` | `sqlfluffrs.RsToken.stringify` | دالة |
| `سقلفلوفرس_رس_توكين_ضبط_بارينت` | `sqlfluffrs.RsToken.set_parent` | دالة |
| `سقلفلوفرس_رس_توكين_عدد_سيجمينتس` | `sqlfluffrs.RsToken.count_segments` | دالة |
| `سقلفلوفرس_رس_توكين_كلاس_هل_نوع` | `sqlfluffrs.RsToken.class_is_type` | دالة |
| `سقلفلوفرس_رس_توكين_مسار_إلى` | `sqlfluffrs.RsToken.path_to` | دالة |
| `سقلفلوفرس_رس_توكين_هل_راو` | `sqlfluffrs.RsToken.is_raw` | دالة |
| `سقلفلوفرس_رس_توكين_هل_نوع` | `sqlfluffrs.RsToken.is_type` | دالة |
| `سقلفلوفرس_رس_توكين_يديت` | `sqlfluffrs.RsToken.edit` | دالة |
| `سقلفلوفرس_رس_توكين_ينفاليدات_كاتشيس` | `sqlfluffrs.RsToken.invalidate_caches` | دالة |
| `سقلفلوفرس_رس_تيمبلاتيد_ملف` | `sqlfluffrs.RsTemplatedFile` | دالة |
| `سقلفلوفرس_رس_تيمبلاتيد_ملف_جلب_سطر_بوس_من_حرف_بوس` | `sqlfluffrs.RsTemplatedFile.get_line_pos_of_char_pos` | دالة |
| `سقلفلوفرس_رس_تيمبلاتيد_ملف_ساورك_بوسيتيون_قاموس_فروم_شريحة` | `sqlfluffrs.RsTemplatedFile.source_position_dict_from_slice` | دالة |
| `سقلفلوفرس_رس_تيمبلاتيد_ملف_شريحة` | `sqlfluffrs.RsTemplatedFileSlice` | دالة |
| `سقلفلوفرس_رس_تيمبلاتيد_ملف_فروم_نص` | `sqlfluffrs.RsTemplatedFile.from_string` | دالة |
| `سقلفلوفرس_رس_تيمبلاتيد_ملف_هل_ساورك_شريحة_ليتيرال` | `sqlfluffrs.RsTemplatedFile.is_source_slice_literal` | دالة |
| `سقلفلوفرس_رس_راو_ملف_شريحة` | `sqlfluffrs.RsRawFileSlice` | دالة |
| `سقلفلوفرس_رس_راو_ملف_شريحة_ساورك_شريحة` | `sqlfluffrs.RsRawFileSlice.source_slice` | دالة |
| `سقلفلوفرس_رس_راو_ملف_شريحة_نهاية_ساورك_يدكس` | `sqlfluffrs.RsRawFileSlice.end_source_idx` | دالة |
| `سقلفلوفرس_رس_طابق_نتيجة` | `sqlfluffrs.RsMatchResult` | دالة |
| `سقلفلوفرس_رس_طابق_نتيجة_ابلي_اس_تري` | `sqlfluffrs.RsMatchResult.apply_as_tree` | دالة |
| `سقلفلوفرس_رس_طابق_نتيجة_هل_يمبتي` | `sqlfluffrs.RsMatchResult.is_empty` | دالة |
| `سقلفلوفرس_رس_كاس_فولد` | `sqlfluffrs.RsCaseFold` | دالة |
| `سقلفلوفرس_رس_كاس_فولد_لاشيء` | `sqlfluffrs.RsCaseFold.none` | دالة |
| `سقلفلوفرس_رس_كاس_فولد_لوير` | `sqlfluffrs.RsCaseFold.lower` | دالة |
| `سقلفلوفرس_رس_كاس_فولد_وبير` | `sqlfluffrs.RsCaseFold.upper` | دالة |
| `سقلفلوفرس_رس_ليكسير` | `sqlfluffrs.RsLexer` | دالة |
| `سقلفلوفرس_رس_نود` | `sqlfluffrs.RsNode` | دالة |
| `سقلفلوفرس_رس_نود_إلى_صف` | `sqlfluffrs.RsNode.to_tuple` | دالة |
| `سقلفلوفرس_رس_نود_اس_ريكورد` | `sqlfluffrs.RsNode.as_record` | دالة |
| `سقلفلوفرس_رس_نود_تشيلدرين` | `sqlfluffrs.RsNode.children` | دالة |
| `سقلفلوفرس_رس_نود_كلاس_أنواع` | `sqlfluffrs.RsNode.class_types` | دالة |
| `سقلفلوفرس_رس_نود_هل_كود` | `sqlfluffrs.RsNode.is_code` | دالة |
| `سقلفلوفرس_رس_نود_هل_يمبتي` | `sqlfluffrs.RsNode.is_empty` | دالة |
| `سقلفلوفرس_رس_نود_ينستانك_أنواع` | `sqlfluffrs.RsNode.instance_types` | دالة |
| `سقلفلوفرس_رس_هاندل` | `sqlfluffrs.RsHandle` | دالة |
| `سقلفلوفرس_رس_هاندل_بلوك_نوع` | `sqlfluffrs.RsHandle.block_type` | دالة |
| `سقلفلوفرس_رس_هاندل_بلوك_ويد` | `sqlfluffrs.RsHandle.block_uuid` | دالة |
| `سقلفلوفرس_رس_هاندل_تريم_بدء` | `sqlfluffrs.RsHandle.trim_start` | دالة |
| `سقلفلوفرس_رس_هاندل_تريم_تشارس` | `sqlfluffrs.RsHandle.trim_chars` | دالة |
| `سقلفلوفرس_رس_هاندل_جلب_بارينت` | `sqlfluffrs.RsHandle.get_parent` | دالة |
| `سقلفلوفرس_رس_هاندل_جلب_تشيلد` | `sqlfluffrs.RsHandle.get_child` | دالة |
| `سقلفلوفرس_رس_هاندل_جلب_تشيلدرين` | `sqlfluffrs.RsHandle.get_children` | دالة |
| `سقلفلوفرس_رس_هاندل_ديسيندانت_نوع_ضبط` | `sqlfluffrs.RsHandle.descendant_type_set` | دالة |
| `سقلفلوفرس_رس_هاندل_راو_سيجمينتس` | `sqlfluffrs.RsHandle.raw_segments` | دالة |
| `سقلفلوفرس_رس_هاندل_ريكورسيف_كراول` | `sqlfluffrs.RsHandle.recursive_crawl` | دالة |
| `سقلفلوفرس_رس_هاندل_ريكورسيف_كراول_كل` | `sqlfluffrs.RsHandle.recursive_crawl_all` | دالة |
| `سقلفلوفرس_رس_هاندل_كاسيفولد` | `sqlfluffrs.RsHandle.casefold` | دالة |
| `سقلفلوفرس_رس_هاندل_كلاس_أنواع` | `sqlfluffrs.RsHandle.class_types` | دالة |
| `سقلفلوفرس_رس_هاندل_كلاس_نوع` | `sqlfluffrs.RsHandle.class_type` | دالة |
| `سقلفلوفرس_رس_هاندل_كوتيد_قيمة` | `sqlfluffrs.RsHandle.quoted_value` | دالة |
| `سقلفلوفرس_رس_هاندل_مسار_إلى` | `sqlfluffrs.RsHandle.path_to` | دالة |
| `سقلفلوفرس_رس_هاندل_هل_راو` | `sqlfluffrs.RsHandle.is_raw` | دالة |
| `سقلفلوفرس_رس_هاندل_هل_نوع` | `sqlfluffrs.RsHandle.is_type` | دالة |
| `سقلفلوفرس_رس_هاندل_هل_يمبليسيت` | `sqlfluffrs.RsHandle.is_implicit` | دالة |
| `سقلفلوفرس_رس_هاندل_يسكاب_ريبلاسيمينتس` | `sqlfluffrs.RsHandle.escape_replacements` | دالة |
| `سقلفلوفرس_رس_هاندل_ينستانك_أنواع` | `sqlfluffrs.RsHandle.instance_types` | دالة |
| `سقلفلوفرس_سقلفلوفرس_ريفلو_تسلسل` | `sqlfluffrs.sqlfluffrs.reflow_sequence` | دالة |
| `سقلفلوفرس_سقلفلوفرس_كب_01_فيولاتيونس` | `sqlfluffrs.sqlfluffrs.cp01_violations` | دالة |
| `سقلفلوفرس_سقلفلوفرس_كب_03_فيولاتيونس` | `sqlfluffrs.sqlfluffrs.cp03_violations` | دالة |
| `سقلفلوفرس_سقلفلوفرس_كب_04_فيولاتيونس` | `sqlfluffrs.sqlfluffrs.cp04_violations` | دالة |
| `سقلفلوفرس_سقلفلوفرس_ينجين_بارس_باثس` | `sqlfluffrs.sqlfluffrs.engine_parse_paths` | دالة |
| `سقلفلوفرس_سقلفلوفرس_ينجين_ريندير_نص` | `sqlfluffrs.sqlfluffrs.engine_render_string` | دالة |
| `سقلفلوفرس_سقلفلوفرس_ميسينج_REF_بريفيكس` | `sqlfluffrs.sqlfluffrs.MISSING_REF_PREFIX` | ثابت |
| `سقلفلوفرس_ميسينج_REF_بريفيكس` | `sqlfluffrs.MISSING_REF_PREFIX` | ثابت |
