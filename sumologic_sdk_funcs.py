"""مولّد تلقائياً — مكتبة sumologic_sdk لـ APL.

مكتبة sumologic_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sumologic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUMOLOGIC_SDK_FUNCS = {
    "سومولوجيك_سومولوجيك_سومو_لوجيك": "sumologic.sumologic.SumoLogic",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_أضف_عناصر_إلى_كس_طابق_قائمة": "sumologic.sumologic.SumoLogic.add_items_to_cse_match_list",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_أضف_ينديكاتورس_إلى_كس_ثريت_ينتيل_ساورك": "sumologic.sumologic.SumoLogic.add_indicators_to_cse_threat_intel_source",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_جديد_فيلد": "sumologic.sumologic.SumoLogic.create_new_field",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_ساورك": "sumologic.sumologic.SumoLogic.create_source",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_فولدير": "sumologic.sumologic.SumoLogic.create_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_فيلد_يكستراكتيون_رول": "sumologic.sumologic.SumoLogic.create_field_extraction_rule",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_كس_ثريت_ينتيل_ساورك": "sumologic.sumologic.SumoLogic.create_cse_threat_intel_source",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_كس_طابق_قائمة": "sumologic.sumologic.SumoLogic.create_cse_match_list",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_كس_كوستوم_ينسيغت": "sumologic.sumologic.SumoLogic.create_cse_custom_insight",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_كوليكتور": "sumologic.sumologic.SumoLogic.create_collector",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_كونتينت": "sumologic.sumologic.SumoLogic.create_content",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_كونيكتيون": "sumologic.sumologic.SumoLogic.create_connection",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_لوكوب_تابل": "sumologic.sumologic.SumoLogic.create_lookup_table",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_متري_رول": "sumologic.sumologic.SumoLogic.create_metric_rule",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_إنشاء_يكسبلورير_عرض": "sumologic.sumologic.SumoLogic.create_explorer_view",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف": "sumologic.sumologic.SumoLogic.delete",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_ساورك": "sumologic.sumologic.SumoLogic.delete_source",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_سيرتش_جوب": "sumologic.sumologic.SumoLogic.delete_search_job",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_فولدير": "sumologic.sumologic.SumoLogic.delete_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_فيلد_يكستراكتيون_رول": "sumologic.sumologic.SumoLogic.delete_field_extraction_rule",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_كس_ثريت_ينتيل_ساورك": "sumologic.sumologic.SumoLogic.delete_cse_threat_intel_source",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_كس_ثريت_ينتيل_ينديكاتور": "sumologic.sumologic.SumoLogic.delete_cse_threat_intel_indicator",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_كس_طابق_قائمة": "sumologic.sumologic.SumoLogic.delete_cse_match_list",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_كوليكتور": "sumologic.sumologic.SumoLogic.delete_collector",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_كونتينت": "sumologic.sumologic.SumoLogic.delete_content",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_كونيكتيون": "sumologic.sumologic.SumoLogic.delete_connection",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_لوكوب_تابل": "sumologic.sumologic.SumoLogic.delete_lookup_table",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_متري_رول": "sumologic.sumologic.SumoLogic.delete_metric_rule",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_مونيتور_فولدير": "sumologic.sumologic.SumoLogic.delete_monitor_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_يكسبلورير_عرض": "sumologic.sumologic.SumoLogic.delete_explorer_view",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_احذف_يكسيستينج_فيلد": "sumologic.sumologic.SumoLogic.delete_existing_field",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_انسخ_فولدير": "sumologic.sumologic.SumoLogic.copy_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_انسخ_كونتينت": "sumologic.sumologic.SumoLogic.copy_content",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_بدء_ريبورت": "sumologic.sumologic.SumoLogic.start_report",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_بوت": "sumologic.sumologic.SumoLogic.put",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_بوست": "sumologic.sumologic.SumoLogic.post",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_بوست_ملف": "sumologic.sumologic.SumoLogic.post_file",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_تزامن_فولدير": "sumologic.sumologic.SumoLogic.sync_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_تشيك_اب_ينستال_ستاتوس": "sumologic.sumologic.SumoLogic.check_app_install_status",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_تشيك_احذف_ستاتوس": "sumologic.sumologic.SumoLogic.check_delete_status",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_تشيك_انسخ_ستاتوس": "sumologic.sumologic.SumoLogic.check_copy_status",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_تشيك_تزامن_فولدير": "sumologic.sumologic.SumoLogic.check_sync_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_تشيك_لوكوب_ستاتوس": "sumologic.sumologic.SumoLogic.check_lookup_status",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_تشيك_يكسبورت_ستاتوس": "sumologic.sumologic.SumoLogic.check_export_status",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_تشيك_يمبورت_ستاتوس": "sumologic.sumologic.SumoLogic.check_import_status",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب": "sumologic.sumologic.SumoLogic.get",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_ابس": "sumologic.sumologic.SumoLogic.get_apps",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_افيلابل_بويلدس": "sumologic.sumologic.SumoLogic.get_available_builds",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_بارينت_فولدير_يد": "sumologic.sumologic.SumoLogic.get_parent_folder_id",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_بيرسونال_فولدير": "sumologic.sumologic.SumoLogic.get_personal_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_تشيلدرين_فولدير": "sumologic.sumologic.SumoLogic.get_children_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_جلوبال_فولدير": "sumologic.sumologic.SumoLogic.get_global_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_روت_فولدير": "sumologic.sumologic.SumoLogic.get_root_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_فولدير": "sumologic.sumologic.SumoLogic.get_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_فير_حسب_يد": "sumologic.sumologic.SumoLogic.get_fer_by_id",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_فيرسيونيد_يندبوينت": "sumologic.sumologic.SumoLogic.get_versioned_endpoint",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كس_ثريت_ينتيل_ساورسيس": "sumologic.sumologic.SumoLogic.get_cse_threat_intel_sources",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كس_ثريت_ينتيل_ينديكاتورس": "sumologic.sumologic.SumoLogic.get_cse_threat_intel_indicators",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كس_رول_تونينج_يكسبريسيونس": "sumologic.sumologic.SumoLogic.get_cse_rule_tuning_expressions",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كس_روليس": "sumologic.sumologic.SumoLogic.get_cse_rules",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كس_سجل_مابينجس": "sumologic.sumologic.SumoLogic.get_cse_log_mappings",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كس_طابق_ليستس": "sumologic.sumologic.SumoLogic.get_cse_match_lists",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كس_كوستوم_ينتيتي_أنواع": "sumologic.sumologic.SumoLogic.get_cse_custom_entity_types",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كس_كوستوم_ينسيغتس": "sumologic.sumologic.SumoLogic.get_cse_custom_insights",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كل_فيلد_يكستراكتيون_روليس": "sumologic.sumologic.SumoLogic.get_all_field_extraction_rules",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كل_فيلدس": "sumologic.sumologic.SumoLogic.get_all_fields",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كونتينت": "sumologic.sumologic.SumoLogic.get_content",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كونتينت_عنصر_حسب_مسار": "sumologic.sumologic.SumoLogic.get_content_item_by_path",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_كونتينت_مسار": "sumologic.sumologic.SumoLogic.get_content_path",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_لوكوب_تابل": "sumologic.sumologic.SumoLogic.get_lookup_table",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_ملف": "sumologic.sumologic.SumoLogic.get_file",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_يكسبلورير_عروض": "sumologic.sumologic.SumoLogic.get_explorer_views",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_يكسبورت_كونتينت_نتيجة": "sumologic.sumologic.SumoLogic.get_export_content_result",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_جلب_يكسيستينج_فيلد": "sumologic.sumologic.SumoLogic.get_existing_field",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_حدّث_ساورك": "sumologic.sumologic.SumoLogic.update_source",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_حدّث_فولدير": "sumologic.sumologic.SumoLogic.update_folder",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_حدّث_فيلد_يكستراكتيون_روليس": "sumologic.sumologic.SumoLogic.update_field_extraction_rules",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_حدّث_كوليكتور": "sumologic.sumologic.SumoLogic.update_collector",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_حدّث_كونيكتيون": "sumologic.sumologic.SumoLogic.update_connection",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_حدّث_لوكوب_تابل": "sumologic.sumologic.SumoLogic.update_lookup_table",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_داشبورد": "sumologic.sumologic.SumoLogic.dashboard",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_داشبورد_بيانات": "sumologic.sumologic.SumoLogic.dashboard_data",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_داشبوردس": "sumologic.sumologic.SumoLogic.dashboards",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_ريبورت_ستاتوس": "sumologic.sumologic.SumoLogic.report_status",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_ريبورت_نتيجة": "sumologic.sumologic.SumoLogic.report_result",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_ساورسيس": "sumologic.sumologic.SumoLogic.sources",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_ساورك": "sumologic.sumologic.SumoLogic.source",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_سيرتش_جوب": "sumologic.sumologic.SumoLogic.search_job",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_سيرتش_جوب_ريكوردس": "sumologic.sumologic.SumoLogic.search_job_records",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_سيرتش_جوب_ستاتوس": "sumologic.sumologic.SumoLogic.search_job_status",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_سيرتش_جوب_ميساجيس": "sumologic.sumologic.SumoLogic.search_job_messages",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_سيرتش_ميتريكس": "sumologic.sumologic.SumoLogic.search_metrics",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_ضبط_مونيتورس_بيرميسيونس": "sumologic.sumologic.SumoLogic.set_monitors_permissions",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_فولدير_نوت_يكسيست": "sumologic.sumologic.SumoLogic.folder_not_exist",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_فيتش_متري_بيانات_بوينتس": "sumologic.sumologic.SumoLogic.fetch_metric_data_points",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_كوليكتور": "sumologic.sumologic.SumoLogic.collector",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_كوليكتورس": "sumologic.sumologic.SumoLogic.collectors",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_كونيكتيون": "sumologic.sumologic.SumoLogic.connection",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_موف_كونتينت": "sumologic.sumologic.SumoLogic.move_content",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_وبلود_كسف_لوكوب_تابل": "sumologic.sumologic.SumoLogic.upload_csv_lookup_table",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_يديت_لوكوب_تابل": "sumologic.sumologic.SumoLogic.edit_lookup_table",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_يكسبورت_كونتينت": "sumologic.sumologic.SumoLogic.export_content",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_يكسبورت_مونيتورس": "sumologic.sumologic.SumoLogic.export_monitors",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_يمبتي_لوكوب_تابل": "sumologic.sumologic.SumoLogic.empty_lookup_table",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_يمبورت_كونتينت": "sumologic.sumologic.SumoLogic.import_content",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_يمبورت_مونيتورس": "sumologic.sumologic.SumoLogic.import_monitors",
    "سومولوجيك_سومولوجيك_سومو_لوجيك_ينستال_اب": "sumologic.sumologic.SumoLogic.install_app",
}

SUMOLOGIC_SDK_CONSTS = {
}

IMPORT_MODULES = ['sumologic', 'sumologic.sumologic']
IMPORT_CHECK = r"(?<![\w.])(?:sumologic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUMOLOGIC_SDK_HELP = [
    "# sumologic_sdk - مكتبة sumologic_sdk للغة APL",
]

_SUMOLOGIC_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sumologic_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUMOLOGIC_SDK_CONSTS:
        return SUMOLOGIC_SDK_CONSTS[word]
    if word in SUMOLOGIC_SDK_FUNCS:
        return SUMOLOGIC_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUMOLOGIC_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUMOLOGIC_SDK_TOKEN.sub(_sumologic_sdk_replace, text)
