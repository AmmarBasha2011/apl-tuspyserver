"""مولّد تلقائياً — مكتبة tuspyserver لـ APL.

مكتبة tuspyserver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tuspyserver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TUSPYSERVER_FUNCS = {
    "توسبيسيرفير_بارامس_توس_وبلود_بارامس": "tuspyserver.params.TusUploadParams",
    "توسبيسيرفير_راوتير_إنشاء_توس_راوتير": "tuspyserver.router.create_tus_router",
    "توسبيسيرفير_راوتير_توس_API_راوت": "tuspyserver.router.TusAPIRoute",
    "توسبيسيرفير_راوتير_توس_API_راوت_مطابقات": "tuspyserver.router.TusAPIRoute.matches",
    "توسبيسيرفير_راوتير_توس_API_راوت_هاندل": "tuspyserver.router.TusAPIRoute.handle",
    "توسبيسيرفير_راوتير_توس_راوتير_خيارات": "tuspyserver.router.TusRouterOptions",
    "توسبيسيرفير_راوتير_نوب": "tuspyserver.router.noop",
    "توسبيسيرفير_راوتيس_تيرميناتيون_تيرميناتيون_يكستينسيون_راوتيس": "tuspyserver.routes.termination.termination_extension_routes",
    "توسبيسيرفير_راوتيس_كريتيون_كريتيون_يكستينسيون_راوتيس": "tuspyserver.routes.creation.creation_extension_routes",
    "توسبيسيرفير_راوتيس_كور_كور_راوتيس": "tuspyserver.routes.core.core_routes",
    "توسبيسيرفير_ريكويست_جلب_ريكويست_هيديرس": "tuspyserver.request.get_request_headers",
    "توسبيسيرفير_ريكويست_ماك_ريكويست_تشونكس_ديب": "tuspyserver.request.make_request_chunks_dep",
    "توسبيسيرفير_ستوراج_توس_ستوراج": "tuspyserver.storage.TusStorage",
    "توسبيسيرفير_ستوراج_توس_ستوراج_ألحق": "tuspyserver.storage.TusStorage.append",
    "توسبيسيرفير_ستوراج_توس_ستوراج_إنشاء": "tuspyserver.storage.TusStorage.create",
    "توسبيسيرفير_ستوراج_توس_ستوراج_احذف": "tuspyserver.storage.TusStorage.delete",
    "توسبيسيرفير_ستوراج_توس_ستوراج_اقرأ": "tuspyserver.storage.TusStorage.read",
    "توسبيسيرفير_ستوراج_توس_ستوراج_اقرأ_معلومات": "tuspyserver.storage.TusStorage.read_info",
    "توسبيسيرفير_ستوراج_توس_ستوراج_اكتب_معلومات": "tuspyserver.storage.TusStorage.write_info",
    "توسبيسيرفير_ستوراج_توس_ستوراج_حجم": "tuspyserver.storage.TusStorage.size",
    "توسبيسيرفير_ستوراج_توس_ستوراج_فلوش": "tuspyserver.storage.TusStorage.flush",
    "توسبيسيرفير_ستوراج_توس_ستوراج_فيناليز": "tuspyserver.storage.TusStorage.finalize",
    "توسبيسيرفير_ستوراج_توس_ستوراج_قائمة_ويدس": "tuspyserver.storage.TusStorage.list_uids",
    "توسبيسيرفير_ستوراج_توس_ستوراج_قفل": "tuspyserver.storage.TusStorage.lock",
    "توسبيسيرفير_ستوراج_توس_ستوراج_لوكاتيون": "tuspyserver.storage.TusStorage.location",
    "توسبيسيرفير_ستوراج_توس_ستوراج_يكسيستس": "tuspyserver.storage.TusStorage.exists",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج": "tuspyserver.storage.s3.S3Storage",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_ألحق": "tuspyserver.storage.s3.S3Storage.append",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_إنشاء": "tuspyserver.storage.s3.S3Storage.create",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_احذف": "tuspyserver.storage.s3.S3Storage.delete",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_اقرأ": "tuspyserver.storage.s3.S3Storage.read",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_اقرأ_معلومات": "tuspyserver.storage.s3.S3Storage.read_info",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_اكتب_معلومات": "tuspyserver.storage.s3.S3Storage.write_info",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_حجم": "tuspyserver.storage.s3.S3Storage.size",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_فلوش": "tuspyserver.storage.s3.S3Storage.flush",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_فيناليز": "tuspyserver.storage.s3.S3Storage.finalize",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_قائمة_ويدس": "tuspyserver.storage.s3.S3Storage.list_uids",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_قفل": "tuspyserver.storage.s3.S3Storage.lock",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_لوكاتيون": "tuspyserver.storage.s3.S3Storage.location",
    "توسبيسيرفير_ستوراج_س_3_S_3_ستوراج_يكسيستس": "tuspyserver.storage.s3.S3Storage.exists",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج": "tuspyserver.storage.local.LocalFileStorage",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_ألحق": "tuspyserver.storage.local.LocalFileStorage.append",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_إنشاء": "tuspyserver.storage.local.LocalFileStorage.create",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_احذف": "tuspyserver.storage.local.LocalFileStorage.delete",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_اقرأ": "tuspyserver.storage.local.LocalFileStorage.read",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_اقرأ_معلومات": "tuspyserver.storage.local.LocalFileStorage.read_info",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_اكتب_معلومات": "tuspyserver.storage.local.LocalFileStorage.write_info",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_حجم": "tuspyserver.storage.local.LocalFileStorage.size",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_فلوش": "tuspyserver.storage.local.LocalFileStorage.flush",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_فيناليز": "tuspyserver.storage.local.LocalFileStorage.finalize",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_قائمة_ويدس": "tuspyserver.storage.local.LocalFileStorage.list_uids",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_قفل": "tuspyserver.storage.local.LocalFileStorage.lock",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_لوكاتيون": "tuspyserver.storage.local.LocalFileStorage.location",
    "توسبيسيرفير_ستوراج_لوكال_لوكال_ملف_ستوراج_يكسيستس": "tuspyserver.storage.local.LocalFileStorage.exists",
    "توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف": "tuspyserver.storage_file.StorageUploadFile",
    "توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_احذف": "tuspyserver.storage_file.StorageUploadFile.remove",
    "توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_افتح": "tuspyserver.storage_file.StorageUploadFile.open",
    "توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_اقرأ": "tuspyserver.storage_file.StorageUploadFile.read",
    "توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_ريلود": "tuspyserver.storage_file.StorageUploadFile.reload",
    "توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_ساف": "tuspyserver.storage_file.StorageUploadFile.save",
    "توسبيسيرفير_ستوراج_ملف_ستوراج_وبلود_ملف_فيناليز": "tuspyserver.storage_file.StorageUploadFile.finalize",
    "توسبيسيرفير_قفل_اكوير_وبلود_قفل": "tuspyserver.lock.acquire_upload_lock",
    "توسبيسيرفير_قفل_قفل_مهلة_خطأ": "tuspyserver.lock.LockTimeoutError",
    "توسبيسيرفير_قفل_لوكينج_افيلابل": "tuspyserver.lock.locking_available",
    "توسبيسيرفير_قفل_ملف_قفل": "tuspyserver.lock.FileLock",
    "توسبيسيرفير_قفل_ملف_قفل_اكوير": "tuspyserver.lock.FileLock.acquire",
    "توسبيسيرفير_قفل_ملف_قفل_جلب_فد": "tuspyserver.lock.FileLock.get_fd",
    "توسبيسيرفير_قفل_ملف_قفل_ريليس": "tuspyserver.lock.FileLock.release",
    "توسبيسيرفير_معلومات_توس_وبلود_معلومات": "tuspyserver.info.TusUploadInfo",
    "توسبيسيرفير_معلومات_توس_وبلود_معلومات_ديسيرياليز": "tuspyserver.info.TusUploadInfo.deserialize",
    "توسبيسيرفير_معلومات_توس_وبلود_معلومات_سيرياليز": "tuspyserver.info.TusUploadInfo.serialize",
    "توسبيسيرفير_ملف_توس_وبلود_ملف": "tuspyserver.file.TusUploadFile",
    "توسبيسيرفير_ملف_توس_وبلود_ملف_إنشاء": "tuspyserver.file.TusUploadFile.create",
    "توسبيسيرفير_ملف_توس_وبلود_ملف_احذف": "tuspyserver.file.TusUploadFile.delete",
    "توسبيسيرفير_ملف_توس_وبلود_ملف_احذف_2": "tuspyserver.file.TusUploadFile.remove",
    "توسبيسيرفير_ملف_توس_وبلود_ملف_افتح": "tuspyserver.file.TusUploadFile.open",
    "توسبيسيرفير_ملف_توس_وبلود_ملف_اقرأ": "tuspyserver.file.TusUploadFile.read",
    "توسبيسيرفير_ملف_توس_وبلود_ملف_ساف": "tuspyserver.file.TusUploadFile.save",
    "توسبيسيرفير_ملف_توس_وبلود_ملف_فيناليز": "tuspyserver.file.TusUploadFile.finalize",
    "توسبيسيرفير_ملف_جك_فيليس": "tuspyserver.file.gc_files",
    "توسبيسيرفير_ملف_قائمة_فيليس": "tuspyserver.file.list_files",
}

TUSPYSERVER_CONSTS = {
    "توسبيسيرفير_ستوراج_س_3_S3_MAX_PARTS": "tuspyserver.storage.s3.S3_MAX_PARTS",
    "توسبيسيرفير_ستوراج_س_3_S3_MIN_PART_SIZE": "tuspyserver.storage.s3.S3_MIN_PART_SIZE",
    "توسبيسيرفير_قفل_LOCK_POLL_ينتيرفال": "tuspyserver.lock.LOCK_POLL_INTERVAL",
    "توسبيسيرفير_قفل_افتراضي_LOCK_مهلة": "tuspyserver.lock.DEFAULT_LOCK_TIMEOUT",
}

IMPORT_MODULES = ['tuspyserver', 'tuspyserver.file', 'tuspyserver.info', 'tuspyserver.lock', 'tuspyserver.params', 'tuspyserver.request', 'tuspyserver.router', 'tuspyserver.routes.core', 'tuspyserver.routes.creation', 'tuspyserver.routes.termination', 'tuspyserver.storage', 'tuspyserver.storage.local', 'tuspyserver.storage.s3', 'tuspyserver.storage_file']
IMPORT_CHECK = r"(?<![\w.])(?:tuspyserver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TUSPYSERVER_HELP = [
    "# tuspyserver - مكتبة tuspyserver للغة APL",
]

_TUSPYSERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tuspyserver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TUSPYSERVER_CONSTS:
        return TUSPYSERVER_CONSTS[word]
    if word in TUSPYSERVER_FUNCS:
        return TUSPYSERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TUSPYSERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TUSPYSERVER_TOKEN.sub(_tuspyserver_replace, text)
