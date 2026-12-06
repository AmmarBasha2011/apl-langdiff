"""مولّد تلقائياً — مكتبة langdiff لـ APL.

مكتبة langdiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langdiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGDIFF_FUNCS = {
    "لانجديف_بارسير_بارسير_بارس_بارتيال_جسون": "langdiff.parser.parser.parse_partial_json",
    "لانجديف_بارسير_بارسير_بارسير": "langdiff.parser.parser.Parser",
    "لانجديف_بارسير_بارسير_بارسير_بوش": "langdiff.parser.parser.Parser.push",
    "لانجديف_بارسير_بارسير_بارسير_كومبليت": "langdiff.parser.parser.Parser.complete",
    "لانجديف_بارسير_ديكودير_جلب_ديكودير": "langdiff.parser.decoder.get_decoder",
    "لانجديف_بارسير_ديكودير_جلب_مخزّن_نوع_ادابتير": "langdiff.parser.decoder.get_cached_type_adapter",
    "لانجديف_بارسير_ديكودير_ضبط_نوع_ادابتير_ذاكرة_مؤقتة_حجم": "langdiff.parser.decoder.set_type_adapter_cache_size",
    "لانجديف_بارسير_موديل_اتوم": "langdiff.parser.model.Atom",
    "لانجديف_بارسير_موديل_اتوم_حدّث": "langdiff.parser.model.Atom.update",
    "لانجديف_بارسير_موديل_اتوم_كومبليت": "langdiff.parser.model.Atom.complete",
    "لانجديف_بارسير_موديل_بيدانتيك_نوع": "langdiff.parser.model.PydanticType",
    "لانجديف_بارسير_موديل_ستريمينج_قيمة": "langdiff.parser.model.StreamingValue",
    "لانجديف_بارسير_موديل_ستريمينج_قيمة_حدّث": "langdiff.parser.model.StreamingValue.update",
    "لانجديف_بارسير_موديل_ستريمينج_قيمة_عند_بدء": "langdiff.parser.model.StreamingValue.on_start",
    "لانجديف_بارسير_موديل_ستريمينج_قيمة_عند_كومبليت": "langdiff.parser.model.StreamingValue.on_complete",
    "لانجديف_بارسير_موديل_ستريمينج_قيمة_كومبليت": "langdiff.parser.model.StreamingValue.complete",
    "لانجديف_بارسير_موديل_قائمة": "langdiff.parser.model.List",
    "لانجديف_بارسير_موديل_قائمة_حدّث": "langdiff.parser.model.List.update",
    "لانجديف_بارسير_موديل_قائمة_عند_ألحق": "langdiff.parser.model.List.on_append",
    "لانجديف_بارسير_موديل_قائمة_كومبليت": "langdiff.parser.model.List.complete",
    "لانجديف_بارسير_موديل_نص": "langdiff.parser.model.String",
    "لانجديف_بارسير_موديل_نص_حدّث": "langdiff.parser.model.String.update",
    "لانجديف_بارسير_موديل_نص_عند_ألحق": "langdiff.parser.model.String.on_append",
    "لانجديف_بارسير_موديل_نص_كومبليت": "langdiff.parser.model.String.complete",
    "لانجديف_بارسير_موديل_وبجيكت": "langdiff.parser.model.Object",
    "لانجديف_بارسير_موديل_وبجيكت_إلى_بيدانتيك": "langdiff.parser.model.Object.to_pydantic",
    "لانجديف_بارسير_موديل_وبجيكت_حدّث": "langdiff.parser.model.Object.update",
    "لانجديف_بارسير_موديل_وبجيكت_عند_حدّث": "langdiff.parser.model.Object.on_update",
    "لانجديف_بارسير_موديل_وبجيكت_كومبليت": "langdiff.parser.model.Object.complete",
    "لانجديف_بارسير_موديل_ونوراب_راو_نوع": "langdiff.parser.model.unwrap_raw_type",
    "لانجديف_تراكير_تراك_تشانج": "langdiff.tracker.track_change",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة": "langdiff.tracker.change_tracker.TrackedList",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_أدرج": "langdiff.tracker.change_tracker.TrackedList.insert",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_ألحق": "langdiff.tracker.change_tracker.TrackedList.append",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_اسحب": "langdiff.tracker.change_tracker.TrackedList.pop",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_فهرس": "langdiff.tracker.change_tracker.TrackedList.index",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_مدّد": "langdiff.tracker.change_tracker.TrackedList.extend",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_ونوراب": "langdiff.tracker.change_tracker.TrackedList.unwrap",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_ونوراب_شريحة": "langdiff.tracker.change_tracker.TrackedList.unwrap_slice",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس": "langdiff.tracker.change_tracker.TrackedDict",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس_عناصر": "langdiff.tracker.change_tracker.TrackedDict.items",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس_قيم": "langdiff.tracker.change_tracker.TrackedDict.values",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس_مفاتيح": "langdiff.tracker.change_tracker.TrackedDict.keys",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس_ونوراب": "langdiff.tracker.change_tracker.TrackedDict.unwrap",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_وبجيكت": "langdiff.tracker.change_tracker.TrackedObject",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_وبجيكت_جلب_راو": "langdiff.tracker.change_tracker.TrackedObject.get_raw",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_وبجيكت_ونوراب": "langdiff.tracker.change_tracker.TrackedObject.unwrap",
    "لانجديف_تراكير_تشانج_تراكير_تراكيد_وبجيكت_يسينستانك": "langdiff.tracker.change_tracker.TrackedObject.isinstance",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير": "langdiff.tracker.change_tracker.ChangeTracker",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_تراك": "langdiff.tracker.change_tracker.ChangeTracker.track",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_أدرج": "langdiff.tracker.change_tracker.ChangeTracker.on_list_insert",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_ألحق": "langdiff.tracker.change_tracker.ChangeTracker.on_list_append",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_احذف": "langdiff.tracker.change_tracker.ChangeTracker.on_list_delete",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_ضبط": "langdiff.tracker.change_tracker.ChangeTracker.on_list_set",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_مدّد": "langdiff.tracker.change_tracker.ChangeTracker.on_list_extend",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قاموس_احذف": "langdiff.tracker.change_tracker.ChangeTracker.on_dict_delete",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قاموس_ضبط": "langdiff.tracker.change_tracker.ChangeTracker.on_dict_set",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_وبجيكت_احذف": "langdiff.tracker.change_tracker.ChangeTracker.on_object_delete",
    "لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_وبجيكت_ضبط": "langdiff.tracker.change_tracker.ChangeTracker.on_object_set",
    "لانجديف_تراكير_تشانج_تراكير_ديف_بوفير": "langdiff.tracker.change_tracker.DiffBuffer",
    "لانجديف_تراكير_تشانج_تراكير_ديف_بوفير_فلوش": "langdiff.tracker.change_tracker.DiffBuffer.flush",
    "لانجديف_تراكير_تشانج_تراكير_قاموس_مفتاح": "langdiff.tracker.change_tracker.DictKey",
    "لانجديف_تراكير_تشانجيس_ألحق_وبيراتيون": "langdiff.tracker.changes.AppendOperation",
    "لانجديف_تراكير_تشانجيس_ألحق_وبيراتيون_ابلي": "langdiff.tracker.changes.AppendOperation.apply",
    "لانجديف_تراكير_تشانجيس_ابلي_تشانج": "langdiff.tracker.changes.apply_change",
    "لانجديف_تراكير_تشانجيس_جسون_باتش_ويث_ألحق": "langdiff.tracker.changes.JsonPatchWithAppend",
    "لانجديف_تراكير_تشانجيس_وبيراتيون": "langdiff.tracker.changes.Operation",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير": "langdiff.tracker.impl.JSONPatchChangeTracker",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_أدرج": "langdiff.tracker.impl.JSONPatchChangeTracker.on_list_insert",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_ألحق": "langdiff.tracker.impl.JSONPatchChangeTracker.on_list_append",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_احذف": "langdiff.tracker.impl.JSONPatchChangeTracker.on_list_delete",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_ضبط": "langdiff.tracker.impl.JSONPatchChangeTracker.on_list_set",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_مدّد": "langdiff.tracker.impl.JSONPatchChangeTracker.on_list_extend",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قاموس_احذف": "langdiff.tracker.impl.JSONPatchChangeTracker.on_dict_delete",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قاموس_ضبط": "langdiff.tracker.impl.JSONPatchChangeTracker.on_dict_set",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_وبجيكت_احذف": "langdiff.tracker.impl.JSONPatchChangeTracker.on_object_delete",
    "لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_وبجيكت_ضبط": "langdiff.tracker.impl.JSONPatchChangeTracker.on_object_set",
    "لانجديف_تراكير_يمبل_يفيسينت_JSON_باتش_تشانج_تراكير": "langdiff.tracker.impl.EfficientJSONPatchChangeTracker",
    "لانجديف_تراكير_يمبل_يفيسينت_JSON_باتش_تشانج_تراكير_عند_وبجيكت_ضبط": "langdiff.tracker.impl.EfficientJSONPatchChangeTracker.on_object_set",
}

LANGDIFF_CONSTS = {
}

IMPORT_MODULES = ['langdiff', 'langdiff.parser.decoder', 'langdiff.parser.model', 'langdiff.parser.parser', 'langdiff.tracker', 'langdiff.tracker.change_tracker', 'langdiff.tracker.changes', 'langdiff.tracker.impl']
IMPORT_CHECK = r"(?<![\w.])(?:langdiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGDIFF_HELP = [
    "# langdiff - مكتبة langdiff للغة APL",
]

_LANGDIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langdiff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGDIFF_CONSTS:
        return LANGDIFF_CONSTS[word]
    if word in LANGDIFF_FUNCS:
        return LANGDIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGDIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGDIFF_TOKEN.sub(_langdiff_replace, text)
