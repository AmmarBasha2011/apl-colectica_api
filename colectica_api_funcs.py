"""مولّد تلقائياً — مكتبة colectica_api لـ APL.

مكتبة colectica_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colectica_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLECTICA_API_FUNCS = {
    "كوليكتيكا_ابي_ابي_جلب_جوت_توكين": "colectica_api.api.get_jwtToken",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API": "colectica_api.api.ColecticaBasicAPI",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_أضف_عناصر_إلى_ترانساكتيون": "colectica_api.api.ColecticaBasicAPI.add_items_to_transaction",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_إنشاء_ترانساكتيون": "colectica_api.api.ColecticaBasicAPI.create_transaction",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_تشيك_عناصر": "colectica_api.api.ColecticaBasicAPI.check_items",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_ا_ضبط": "colectica_api.api.ColecticaBasicAPI.get_a_set",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_ا_ضبط_تيبيد": "colectica_api.api.ColecticaBasicAPI.get_a_set_typed",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_ا_ضبط_لاستيد": "colectica_api.api.ColecticaBasicAPI.get_a_set_lasted",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_ان_عنصر": "colectica_api.api.ColecticaBasicAPI.get_an_item",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_عنصر_جسون": "colectica_api.api.ColecticaBasicAPI.get_item_json",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_عنصر_جسونسيت": "colectica_api.api.ColecticaBasicAPI.get_item_jsonset",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_عنصر_ديسكريبتيون": "colectica_api.api.ColecticaBasicAPI.get_item_description",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_عنصر_فيرسيون_هيستوري": "colectica_api.api.ColecticaBasicAPI.get_item_version_history",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_جلب_عنصر_كسمل": "colectica_api.api.ColecticaBasicAPI.get_item_xml",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_حدّث_حالة": "colectica_api.api.ColecticaBasicAPI.update_state",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_ريلاتيونشيب_ماتريكس": "colectica_api.api.ColecticaBasicAPI.relationship_matrix",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_ريلاتيونشيب_ماتريكس_تيبيد": "colectica_api.api.ColecticaBasicAPI.relationship_matrix_typed",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_سيرتش_ريلاتيونشيب_بيسوبجيكت": "colectica_api.api.ColecticaBasicAPI.search_relationship_bysubject",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_سيرتش_ريلاتيونشيب_بيوبجيكت": "colectica_api.api.ColecticaBasicAPI.search_relationship_byobject",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_سيرتش_عناصر": "colectica_api.api.ColecticaBasicAPI.search_items",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_عنصر_كود": "colectica_api.api.ColecticaBasicAPI.item_code",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_عنصر_كود_ينف": "colectica_api.api.ColecticaBasicAPI.item_code_inv",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_كوميت_ترانساكتيون": "colectica_api.api.ColecticaBasicAPI.commit_transaction",
    "كوليكتيكا_ابي_ابي_كوليكتيكا_باسيك_API_كويري_ضبط": "colectica_api.api.ColecticaBasicAPI.query_set",
    "كوليكتيكا_ابي_تيست_عناصر_تيست_عنصر_كود": "colectica_api.test_items.test_item_code",
    "كوليكتيكا_ابي_تيست_عناصر_تيست_نو_سوتش_عنصر_كود": "colectica_api.test_items.test_no_such_item_code",
    "كوليكتيكا_ابي_تيست_عناصر_تيست_نو_سوتش_عنصر_كود_ينف": "colectica_api.test_items.test_no_such_item_code_inv",
    "كوليكتيكا_ابي_كوليكتيكا_احذف_كسمل_نس": "colectica_api.colectica.remove_xml_ns",
    "كوليكتيكا_ابي_كوليكتيكا_بارس_كسمل": "colectica_api.colectica.parse_xml",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_بيانات_كوليكتيون": "colectica_api.colectica.root_to_dict_data_collection",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_بيانات_ملف": "colectica_api.colectica.root_to_dict_data_file",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_تسلسل": "colectica_api.colectica.root_to_dict_sequence",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_ستاتيمينت": "colectica_api.colectica.root_to_dict_statement",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_ستودي": "colectica_api.colectica.root_to_dict_study",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_سيريس": "colectica_api.colectica.root_to_dict_series",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_فاريابل": "colectica_api.colectica.root_to_dict_variable",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_فاريابل_جمّع": "colectica_api.colectica.root_to_dict_variable_group",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كاتيجوري": "colectica_api.colectica.root_to_dict_category",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كود_ضبط": "colectica_api.colectica.root_to_dict_code_set",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كونديتيونال": "colectica_api.colectica.root_to_dict_conditional",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كونسيبت": "colectica_api.colectica.root_to_dict_concept",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كونسيبت_ضبط": "colectica_api.colectica.root_to_dict_concept_set",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كويستيون": "colectica_api.colectica.root_to_dict_question",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كويستيون_اكتيفيتي": "colectica_api.colectica.root_to_dict_question_activity",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كويستيون_جريد": "colectica_api.colectica.root_to_dict_question_grid",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_كويستيون_جمّع": "colectica_api.colectica.root_to_dict_question_group",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_لوب": "colectica_api.colectica.root_to_dict_loop",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_ميتاداتا_باكاج": "colectica_api.colectica.root_to_dict_metadata_package",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_ورجانيزاتيون": "colectica_api.colectica.root_to_dict_organization",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_ينتيرفيوير_ينستروكتيون": "colectica_api.colectica.root_to_dict_interviewer_instruction",
    "كوليكتيكا_ابي_كوليكتيكا_روت_إلى_قاموس_ينسترومينت": "colectica_api.colectica.root_to_dict_instrument",
    "كوليكتيكا_ابي_كوليكتيكا_كوليكتيكا_وبجيكت": "colectica_api.colectica.ColecticaObject",
    "كوليكتيكا_ابي_كوليكتيكا_كوليكتيكا_وبجيكت_جلب_ا_ضبط_إلى_دف": "colectica_api.colectica.ColecticaObject.get_a_set_to_df",
    "كوليكتيكا_ابي_كوليكتيكا_كوليكتيكا_وبجيكت_جلب_كويستيون_كل": "colectica_api.colectica.ColecticaObject.get_question_all",
    "كوليكتيكا_ابي_كوليكتيكا_كوليكتيكا_وبجيكت_جلب_كويستيون_معلومات": "colectica_api.colectica.ColecticaObject.get_question_info",
    "كوليكتيكا_ابي_كوليكتيكا_كوليكتيكا_وبجيكت_عنصر_إلى_قاموس": "colectica_api.colectica.ColecticaObject.item_to_dict",
    "كوليكتيكا_ابي_كوليكتيكا_كوليكتيكا_وبجيكت_عنصر_معلومات_ضبط": "colectica_api.colectica.ColecticaObject.item_info_set",
}

COLECTICA_API_CONSTS = {
}

IMPORT_MODULES = ['colectica_api', 'colectica_api.api', 'colectica_api.colectica', 'colectica_api.test_items']
IMPORT_CHECK = r"(?<![\w.])(?:colectica_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLECTICA_API_HELP = [
    "# colectica_api - مكتبة colectica_api للغة APL",
]

_COLECTICA_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colectica_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLECTICA_API_CONSTS:
        return COLECTICA_API_CONSTS[word]
    if word in COLECTICA_API_FUNCS:
        return COLECTICA_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLECTICA_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLECTICA_API_TOKEN.sub(_colectica_api_replace, text)
