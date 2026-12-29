Last updated: 2026-12-04

# مكتبة tuspyserver للغة APL

مكتبة tuspyserver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tuspyserver`.

## التثبيت

```
عمار مكتبة تحميل tuspyserver
```

أو من داخل مشروعك:

```apl
استورد tuspyserver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tuspyserver`، فلازم تكون متسطبة:

```
pip install tuspyserver
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 81، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `توسبيسيرفير_بارامس_توس_وبلود_بارامس` | `tuspyserver.params.TusUploadParams` | دالة |
| `توسبيسيرفير_راوتير_إنشاء_توس_راوتير` | `tuspyserver.router.create_tus_router` | دالة |
| `توسبيسيرفير_راوتير_توس_API_راوت` | `tuspyserver.router.TusAPIRoute` | دالة |
| `توسبيسيرفير_راوتير_توس_API_راوت_مطابقات` | `tuspyserver.router.TusAPIRoute.matches` | دالة |
| `توسبيسيرفير_راوتير_توس_API_راوت_هاندل` | `tuspyserver.router.TusAPIRoute.handle` | دالة |
| `توسبيسيرفير_راوتير_توس_راوتير_خيارات` | `tuspyserver.router.TusRouterOptions` | دالة |
| `توسبيسيرفير_راوتير_نوب` | `tuspyserver.router.noop` | دالة |
| `توسبيسيرفير_راوتيس_تيرميناتيون_تيرميناتيون_يكستينسيون_راوتيس` | `tuspyserver.routes.termination.termination_extension_routes` | دالة |
| `توسبيسيرفير_راوتيس_كريتيون_كريتيون_يكستينسيون_راوتيس` | `tuspyserver.routes.creation.creation_extension_routes` | دالة |
| `توسبيسيرفير_راوتيس_كور_كور_راوتيس` | `tuspyserver.routes.core.core_routes` | دالة |
| `توسبيسيرفير_ريكويست_جلب_ريكويست_هيديرس` | `tuspyserver.request.get_request_headers` | دالة |
| `توسبيسيرفير_ريكويست_ماك_ريكويست_تشونكس_ديب` | `tuspyserver.request.make_request_chunks_dep` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج` | `tuspyserver.storage.TusStorage` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_ألحق` | `tuspyserver.storage.TusStorage.append` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_إنشاء` | `tuspyserver.storage.TusStorage.create` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_احذف` | `tuspyserver.storage.TusStorage.delete` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_اقرأ` | `tuspyserver.storage.TusStorage.read` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_اقرأ_معلومات` | `tuspyserver.storage.TusStorage.read_info` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_اكتب_معلومات` | `tuspyserver.storage.TusStorage.write_info` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_حجم` | `tuspyserver.storage.TusStorage.size` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_فلوش` | `tuspyserver.storage.TusStorage.flush` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_فيناليز` | `tuspyserver.storage.TusStorage.finalize` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_قائمة_ويدس` | `tuspyserver.storage.TusStorage.list_uids` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_قفل` | `tuspyserver.storage.TusStorage.lock` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_لوكاتيون` | `tuspyserver.storage.TusStorage.location` | دالة |
| `توسبيسيرفير_ستوراج_توس_ستوراج_يكسيستس` | `tuspyserver.storage.TusStorage.exists` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج` | `tuspyserver.storage.s3.S3Storage` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_ألحق` | `tuspyserver.storage.s3.S3Storage.append` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_إنشاء` | `tuspyserver.storage.s3.S3Storage.create` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_احذف` | `tuspyserver.storage.s3.S3Storage.delete` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_اقرأ` | `tuspyserver.storage.s3.S3Storage.read` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_اقرأ_معلومات` | `tuspyserver.storage.s3.S3Storage.read_info` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_اكتب_معلومات` | `tuspyserver.storage.s3.S3Storage.write_info` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_حجم` | `tuspyserver.storage.s3.S3Storage.size` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_فلوش` | `tuspyserver.storage.s3.S3Storage.flush` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_فيناليز` | `tuspyserver.storage.s3.S3Storage.finalize` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_قائمة_ويدس` | `tuspyserver.storage.s3.S3Storage.list_uids` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_قفل` | `tuspyserver.storage.s3.S3Storage.lock` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_لوكاتيون` | `tuspyserver.storage.s3.S3Storage.location` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_يكسيستس` | `tuspyserver.storage.s3.S3Storage.exists` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج` | `tuspyserver.storage.local.LocalFileStorage` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_ألحق` | `tuspyserver.storage.local.LocalFileStorage.append` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_إنشاء` | `tuspyserver.storage.local.LocalFileStorage.create` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_احذف` | `tuspyserver.storage.local.LocalFileStorage.delete` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_اقرأ` | `tuspyserver.storage.local.LocalFileStorage.read` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_اقرأ_معلومات` | `tuspyserver.storage.local.LocalFileStorage.read_info` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_اكتب_معلومات` | `tuspyserver.storage.local.LocalFileStorage.write_info` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_حجم` | `tuspyserver.storage.local.LocalFileStorage.size` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_فلوش` | `tuspyserver.storage.local.LocalFileStorage.flush` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_فيناليز` | `tuspyserver.storage.local.LocalFileStorage.finalize` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_قائمة_ويدس` | `tuspyserver.storage.local.LocalFileStorage.list_uids` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_قفل` | `tuspyserver.storage.local.LocalFileStorage.lock` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_لوكاتيون` | `tuspyserver.storage.local.LocalFileStorage.location` | دالة |
| `توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_يكسيستس` | `tuspyserver.storage.local.LocalFileStorage.exists` | دالة |
| `توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف` | `tuspyserver.storage_file.StorageUploadFile` | دالة |
| `توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_احذف` | `tuspyserver.storage_file.StorageUploadFile.remove` | دالة |
| `توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_افتح` | `tuspyserver.storage_file.StorageUploadFile.open` | دالة |
| `توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_اقرأ` | `tuspyserver.storage_file.StorageUploadFile.read` | دالة |
| `توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_ريلود` | `tuspyserver.storage_file.StorageUploadFile.reload` | دالة |
| `توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_ساف` | `tuspyserver.storage_file.StorageUploadFile.save` | دالة |
| `توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_فيناليز` | `tuspyserver.storage_file.StorageUploadFile.finalize` | دالة |
| `توسبيسيرفير_قفل_اكوير_وبلود_قفل` | `tuspyserver.lock.acquire_upload_lock` | دالة |
| `توسبيسيرفير_قفل_قفل_مهلة_خطأ` | `tuspyserver.lock.LockTimeoutError` | دالة |
| `توسبيسيرفير_قفل_لوكينج_افيلابل` | `tuspyserver.lock.locking_available` | دالة |
| `توسبيسيرفير_قفل_ملف_قفل` | `tuspyserver.lock.FileLock` | دالة |
| `توسبيسيرفير_قفل_ملف_قفل_اكوير` | `tuspyserver.lock.FileLock.acquire` | دالة |
| `توسبيسيرفير_قفل_ملف_قفل_جلب_فد` | `tuspyserver.lock.FileLock.get_fd` | دالة |
| `توسبيسيرفير_قفل_ملف_قفل_ريليس` | `tuspyserver.lock.FileLock.release` | دالة |
| `توسبيسيرفير_معلومات_توس_وبلود_معلومات` | `tuspyserver.info.TusUploadInfo` | دالة |
| `توسبيسيرفير_معلومات_توس_وبلود_معلومات_ديسيرياليز` | `tuspyserver.info.TusUploadInfo.deserialize` | دالة |
| `توسبيسيرفير_معلومات_توس_وبلود_معلومات_سيرياليز` | `tuspyserver.info.TusUploadInfo.serialize` | دالة |
| `توسبيسيرفير_ملف_توس_وبلود_ملف` | `tuspyserver.file.TusUploadFile` | دالة |
| `توسبيسيرفير_ملف_توس_وبلود_ملف_إنشاء` | `tuspyserver.file.TusUploadFile.create` | دالة |
| `توسبيسيرفير_ملف_توس_وبلود_ملف_احذف` | `tuspyserver.file.TusUploadFile.delete` | دالة |
| `توسبيسيرفير_ملف_توس_وبلود_ملف_احذف_2` | `tuspyserver.file.TusUploadFile.remove` | دالة |
| `توسبيسيرفير_ملف_توس_وبلود_ملف_افتح` | `tuspyserver.file.TusUploadFile.open` | دالة |
| `توسبيسيرفير_ملف_توس_وبلود_ملف_اقرأ` | `tuspyserver.file.TusUploadFile.read` | دالة |
| `توسبيسيرفير_ملف_توس_وبلود_ملف_ساف` | `tuspyserver.file.TusUploadFile.save` | دالة |
| `توسبيسيرفير_ملف_توس_وبلود_ملف_فيناليز` | `tuspyserver.file.TusUploadFile.finalize` | دالة |
| `توسبيسيرفير_ملف_جك_فيليس` | `tuspyserver.file.gc_files` | دالة |
| `توسبيسيرفير_ملف_قائمة_فيليس` | `tuspyserver.file.list_files` | دالة |
| `توسبيسيرفير_ستوراج_س_3_S3_MAX_PARTS` | `tuspyserver.storage.s3.S3_MAX_PARTS` | ثابت |
| `توسبيسيرفير_ستوراج_س_3_S3_MIN_PART_SIZE` | `tuspyserver.storage.s3.S3_MIN_PART_SIZE` | ثابت |
| `توسبيسيرفير_قفل_LOCK_POLL_ينتيرفال` | `tuspyserver.lock.LOCK_POLL_INTERVAL` | ثابت |
| `توسبيسيرفير_قفل_افتراضي_LOCK_مهلة` | `tuspyserver.lock.DEFAULT_LOCK_TIMEOUT` | ثابت |
