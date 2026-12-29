Last updated: 2026-12-06

# مكتبة langdiff للغة APL

مكتبة langdiff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `langdiff`.

## التثبيت

```
عمار مكتبة تحميل langdiff
```

أو من داخل مشروعك:

```apl
استورد langdiff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `langdiff`، فلازم تكون متسطبة:

```
pip install langdiff
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 79، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لانجديف_بارسير_بارسير_بارس_بارتيال_جسون` | `langdiff.parser.parser.parse_partial_json` | دالة |
| `لانجديف_بارسير_بارسير_بارسير` | `langdiff.parser.parser.Parser` | دالة |
| `لانجديف_بارسير_بارسير_بارسير_بوش` | `langdiff.parser.parser.Parser.push` | دالة |
| `لانجديف_بارسير_بارسير_بارسير_كومبليت` | `langdiff.parser.parser.Parser.complete` | دالة |
| `لانجديف_بارسير_ديكودير_جلب_ديكودير` | `langdiff.parser.decoder.get_decoder` | دالة |
| `لانجديف_بارسير_ديكودير_جلب_مخزّن_نوع_ادابتير` | `langdiff.parser.decoder.get_cached_type_adapter` | دالة |
| `لانجديف_بارسير_ديكودير_ضبط_نوع_ادابتير_ذاكرة_مؤقتة_حجم` | `langdiff.parser.decoder.set_type_adapter_cache_size` | دالة |
| `لانجديف_بارسير_موديل_اتوم` | `langdiff.parser.model.Atom` | دالة |
| `لانجديف_بارسير_موديل_اتوم_حدّث` | `langdiff.parser.model.Atom.update` | دالة |
| `لانجديف_بارسير_موديل_اتوم_كومبليت` | `langdiff.parser.model.Atom.complete` | دالة |
| `لانجديف_بارسير_موديل_بيدانتيك_نوع` | `langdiff.parser.model.PydanticType` | دالة |
| `لانجديف_بارسير_موديل_ستريمينج_قيمة` | `langdiff.parser.model.StreamingValue` | دالة |
| `لانجديف_بارسير_موديل_ستريمينج_قيمة_حدّث` | `langdiff.parser.model.StreamingValue.update` | دالة |
| `لانجديف_بارسير_موديل_ستريمينج_قيمة_عند_بدء` | `langdiff.parser.model.StreamingValue.on_start` | دالة |
| `لانجديف_بارسير_موديل_ستريمينج_قيمة_عند_كومبليت` | `langdiff.parser.model.StreamingValue.on_complete` | دالة |
| `لانجديف_بارسير_موديل_ستريمينج_قيمة_كومبليت` | `langdiff.parser.model.StreamingValue.complete` | دالة |
| `لانجديف_بارسير_موديل_قائمة` | `langdiff.parser.model.List` | دالة |
| `لانجديف_بارسير_موديل_قائمة_حدّث` | `langdiff.parser.model.List.update` | دالة |
| `لانجديف_بارسير_موديل_قائمة_عند_ألحق` | `langdiff.parser.model.List.on_append` | دالة |
| `لانجديف_بارسير_موديل_قائمة_كومبليت` | `langdiff.parser.model.List.complete` | دالة |
| `لانجديف_بارسير_موديل_نص` | `langdiff.parser.model.String` | دالة |
| `لانجديف_بارسير_موديل_نص_حدّث` | `langdiff.parser.model.String.update` | دالة |
| `لانجديف_بارسير_موديل_نص_عند_ألحق` | `langdiff.parser.model.String.on_append` | دالة |
| `لانجديف_بارسير_موديل_نص_كومبليت` | `langdiff.parser.model.String.complete` | دالة |
| `لانجديف_بارسير_موديل_وبجيكت` | `langdiff.parser.model.Object` | دالة |
| `لانجديف_بارسير_موديل_وبجيكت_إلى_بيدانتيك` | `langdiff.parser.model.Object.to_pydantic` | دالة |
| `لانجديف_بارسير_موديل_وبجيكت_حدّث` | `langdiff.parser.model.Object.update` | دالة |
| `لانجديف_بارسير_موديل_وبجيكت_عند_حدّث` | `langdiff.parser.model.Object.on_update` | دالة |
| `لانجديف_بارسير_موديل_وبجيكت_كومبليت` | `langdiff.parser.model.Object.complete` | دالة |
| `لانجديف_بارسير_موديل_ونوراب_راو_نوع` | `langdiff.parser.model.unwrap_raw_type` | دالة |
| `لانجديف_تراكير_تراك_تشانج` | `langdiff.tracker.track_change` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة` | `langdiff.tracker.change_tracker.TrackedList` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_أدرج` | `langdiff.tracker.change_tracker.TrackedList.insert` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_ألحق` | `langdiff.tracker.change_tracker.TrackedList.append` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_اسحب` | `langdiff.tracker.change_tracker.TrackedList.pop` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_فهرس` | `langdiff.tracker.change_tracker.TrackedList.index` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_مدّد` | `langdiff.tracker.change_tracker.TrackedList.extend` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_ونوراب` | `langdiff.tracker.change_tracker.TrackedList.unwrap` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قائمة_ونوراب_شريحة` | `langdiff.tracker.change_tracker.TrackedList.unwrap_slice` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس` | `langdiff.tracker.change_tracker.TrackedDict` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس_عناصر` | `langdiff.tracker.change_tracker.TrackedDict.items` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس_قيم` | `langdiff.tracker.change_tracker.TrackedDict.values` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس_مفاتيح` | `langdiff.tracker.change_tracker.TrackedDict.keys` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_قاموس_ونوراب` | `langdiff.tracker.change_tracker.TrackedDict.unwrap` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_وبجيكت` | `langdiff.tracker.change_tracker.TrackedObject` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_وبجيكت_جلب_راو` | `langdiff.tracker.change_tracker.TrackedObject.get_raw` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_وبجيكت_ونوراب` | `langdiff.tracker.change_tracker.TrackedObject.unwrap` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تراكيد_وبجيكت_يسينستانك` | `langdiff.tracker.change_tracker.TrackedObject.isinstance` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير` | `langdiff.tracker.change_tracker.ChangeTracker` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_تراك` | `langdiff.tracker.change_tracker.ChangeTracker.track` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_أدرج` | `langdiff.tracker.change_tracker.ChangeTracker.on_list_insert` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_ألحق` | `langdiff.tracker.change_tracker.ChangeTracker.on_list_append` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_احذف` | `langdiff.tracker.change_tracker.ChangeTracker.on_list_delete` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_ضبط` | `langdiff.tracker.change_tracker.ChangeTracker.on_list_set` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قائمة_مدّد` | `langdiff.tracker.change_tracker.ChangeTracker.on_list_extend` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قاموس_احذف` | `langdiff.tracker.change_tracker.ChangeTracker.on_dict_delete` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_قاموس_ضبط` | `langdiff.tracker.change_tracker.ChangeTracker.on_dict_set` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_وبجيكت_احذف` | `langdiff.tracker.change_tracker.ChangeTracker.on_object_delete` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_تشانج_تراكير_عند_وبجيكت_ضبط` | `langdiff.tracker.change_tracker.ChangeTracker.on_object_set` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_ديف_بوفير` | `langdiff.tracker.change_tracker.DiffBuffer` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_ديف_بوفير_فلوش` | `langdiff.tracker.change_tracker.DiffBuffer.flush` | دالة |
| `لانجديف_تراكير_تشانج_تراكير_قاموس_مفتاح` | `langdiff.tracker.change_tracker.DictKey` | دالة |
| `لانجديف_تراكير_تشانجيس_ألحق_وبيراتيون` | `langdiff.tracker.changes.AppendOperation` | دالة |
| `لانجديف_تراكير_تشانجيس_ألحق_وبيراتيون_ابلي` | `langdiff.tracker.changes.AppendOperation.apply` | دالة |
| `لانجديف_تراكير_تشانجيس_ابلي_تشانج` | `langdiff.tracker.changes.apply_change` | دالة |
| `لانجديف_تراكير_تشانجيس_جسون_باتش_ويث_ألحق` | `langdiff.tracker.changes.JsonPatchWithAppend` | دالة |
| `لانجديف_تراكير_تشانجيس_وبيراتيون` | `langdiff.tracker.changes.Operation` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير` | `langdiff.tracker.impl.JSONPatchChangeTracker` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_أدرج` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_list_insert` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_ألحق` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_list_append` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_احذف` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_list_delete` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_ضبط` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_list_set` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قائمة_مدّد` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_list_extend` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قاموس_احذف` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_dict_delete` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_قاموس_ضبط` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_dict_set` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_وبجيكت_احذف` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_object_delete` | دالة |
| `لانجديف_تراكير_يمبل_JSON_باتش_تشانج_تراكير_عند_وبجيكت_ضبط` | `langdiff.tracker.impl.JSONPatchChangeTracker.on_object_set` | دالة |
| `لانجديف_تراكير_يمبل_يفيسينت_JSON_باتش_تشانج_تراكير` | `langdiff.tracker.impl.EfficientJSONPatchChangeTracker` | دالة |
| `لانجديف_تراكير_يمبل_يفيسينت_JSON_باتش_تشانج_تراكير_عند_وبجيكت_ضبط` | `langdiff.tracker.impl.EfficientJSONPatchChangeTracker.on_object_set` | دالة |
