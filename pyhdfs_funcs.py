"""مولّد تلقائياً — مكتبة pyhdfs لـ APL.

مكتبة pyhdfs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyhdfs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYHDFS_FUNCS = {
    "بيهدفس_كونتينت_سوماري": "pyhdfs.ContentSummary",
    "بيهدفس_ملف_تشيكسوم": "pyhdfs.FileChecksum",
    "بيهدفس_ملف_ستاتوس": "pyhdfs.FileStatus",
    "بيهدفس_نوع_كوتا": "pyhdfs.TypeQuota",
    "بيهدفس_هدفس_DS_كوتا_يكسيديد_استثناء": "pyhdfs.HdfsDSQuotaExceededException",
    "بيهدفس_هدفس_IO_استثناء": "pyhdfs.HdfsIOException",
    "بيهدفس_هدفس_NS_كوتا_يكسيديد_استثناء": "pyhdfs.HdfsNSQuotaExceededException",
    "بيهدفس_هدفس_استثناء": "pyhdfs.HdfsException",
    "بيهدفس_هدفس_اكسيس_كونترول_استثناء": "pyhdfs.HdfsAccessControlException",
    "بيهدفس_هدفس_رونتيم_استثناء": "pyhdfs.HdfsRuntimeException",
    "بيهدفس_هدفس_ريتريابل_استثناء": "pyhdfs.HdfsRetriableException",
    "بيهدفس_هدفس_ريموت_استثناء": "pyhdfs.HdfsRemoteException",
    "بيهدفس_هدفس_ستاندبي_استثناء": "pyhdfs.HdfsStandbyException",
    "بيهدفس_هدفس_سنابشوت_استثناء": "pyhdfs.HdfsSnapshotException",
    "بيهدفس_هدفس_سيكوريتي_استثناء": "pyhdfs.HdfsSecurityException",
    "بيهدفس_هدفس_كلينت": "pyhdfs.HdfsClient",
    "بيهدفس_هدفس_كلينت_ألحق": "pyhdfs.HdfsClient.append",
    "بيهدفس_هدفس_كلينت_إنشاء": "pyhdfs.HdfsClient.create",
    "بيهدفس_هدفس_كلينت_إنشاء_سنابشوت": "pyhdfs.HdfsClient.create_snapshot",
    "بيهدفس_هدفس_كلينت_إنشاء_سيملينك": "pyhdfs.HdfsClient.create_symlink",
    "بيهدفس_هدفس_كلينت_احذف": "pyhdfs.HdfsClient.delete",
    "بيهدفس_هدفس_كلينت_احذف_سنابشوت": "pyhdfs.HdfsClient.delete_snapshot",
    "بيهدفس_هدفس_كلينت_احذف_كساتر": "pyhdfs.HdfsClient.remove_xattr",
    "بيهدفس_هدفس_كلينت_افتح": "pyhdfs.HdfsClient.open",
    "بيهدفس_هدفس_كلينت_انسخ_إلى_لوكال": "pyhdfs.HdfsClient.copy_to_local",
    "بيهدفس_هدفس_كلينت_انسخ_فروم_لوكال": "pyhdfs.HdfsClient.copy_from_local",
    "بيهدفس_هدفس_كلينت_جلب_اكتيف_نامينود": "pyhdfs.HdfsClient.get_active_namenode",
    "بيهدفس_هدفس_كلينت_جلب_كساترس": "pyhdfs.HdfsClient.get_xattrs",
    "بيهدفس_هدفس_كلينت_جلب_كونتينت_سوماري": "pyhdfs.HdfsClient.get_content_summary",
    "بيهدفس_هدفس_كلينت_جلب_ملف_تشيكسوم": "pyhdfs.HdfsClient.get_file_checksum",
    "بيهدفس_هدفس_كلينت_جلب_ملف_ستاتوس": "pyhdfs.HdfsClient.get_file_status",
    "بيهدفس_هدفس_كلينت_جلب_هوم_ديريكتوري": "pyhdfs.HdfsClient.get_home_directory",
    "بيهدفس_هدفس_كلينت_رينام": "pyhdfs.HdfsClient.rename",
    "بيهدفس_هدفس_كلينت_رينام_سنابشوت": "pyhdfs.HdfsClient.rename_snapshot",
    "بيهدفس_هدفس_كلينت_ضبط_بيرميسيون": "pyhdfs.HdfsClient.set_permission",
    "بيهدفس_هدفس_كلينت_ضبط_تيميس": "pyhdfs.HdfsClient.set_times",
    "بيهدفس_هدفس_كلينت_ضبط_ريبليكاتيون": "pyhdfs.HdfsClient.set_replication",
    "بيهدفس_هدفس_كلينت_ضبط_كساتر": "pyhdfs.HdfsClient.set_xattr",
    "بيهدفس_هدفس_كلينت_ضبط_ونير": "pyhdfs.HdfsClient.set_owner",
    "بيهدفس_هدفس_كلينت_قائمة_ستاتوس": "pyhdfs.HdfsClient.list_status",
    "بيهدفس_هدفس_كلينت_قائمة_كساترس": "pyhdfs.HdfsClient.list_xattrs",
    "بيهدفس_هدفس_كلينت_كونكات": "pyhdfs.HdfsClient.concat",
    "بيهدفس_هدفس_كلينت_ليستدير": "pyhdfs.HdfsClient.listdir",
    "بيهدفس_هدفس_كلينت_مكديرس": "pyhdfs.HdfsClient.mkdirs",
    "بيهدفس_هدفس_كلينت_والك": "pyhdfs.HdfsClient.walk",
    "بيهدفس_هدفس_كلينت_يكسيستس": "pyhdfs.HdfsClient.exists",
    "بيهدفس_هدفس_كوتا_يكسيديد_استثناء": "pyhdfs.HdfsQuotaExceededException",
    "بيهدفس_هدفس_مسار_هل_نوت_يمبتي_ديريكتوري_استثناء": "pyhdfs.HdfsPathIsNotEmptyDirectoryException",
    "بيهدفس_هدفس_ملف_الريدي_يكسيستس_استثناء": "pyhdfs.HdfsFileAlreadyExistsException",
    "بيهدفس_هدفس_ملف_نوت_فاوند_استثناء": "pyhdfs.HdfsFileNotFoundException",
    "بيهدفس_هدفس_نو_سيرفير_استثناء": "pyhdfs.HdfsNoServerException",
    "بيهدفس_هدفس_هادوب_يليجال_ارجومينت_استثناء": "pyhdfs.HdfsHadoopIllegalArgumentException",
    "بيهدفس_هدفس_هتب_استثناء": "pyhdfs.HdfsHttpException",
    "بيهدفس_هدفس_ونسوبورتيد_وبيراتيون_استثناء": "pyhdfs.HdfsUnsupportedOperationException",
    "بيهدفس_هدفس_يليجال_ارجومينت_استثناء": "pyhdfs.HdfsIllegalArgumentException",
    "بيهدفس_هدفس_ينفاليد_مسار_استثناء": "pyhdfs.HdfsInvalidPathException",
}

PYHDFS_CONSTS = {
    "بيهدفس_افتراضي_PORT": "pyhdfs.DEFAULT_PORT",
    "بيهدفس_ويبهدفس_PATH": "pyhdfs.WEBHDFS_PATH",
}

IMPORT_MODULES = ['pyhdfs']
IMPORT_CHECK = r"(?<![\w.])(?:pyhdfs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYHDFS_HELP = [
    "# pyhdfs - مكتبة pyhdfs للغة APL",
]

_PYHDFS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyhdfs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYHDFS_CONSTS:
        return PYHDFS_CONSTS[word]
    if word in PYHDFS_FUNCS:
        return PYHDFS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYHDFS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYHDFS_TOKEN.sub(_pyhdfs_replace, text)
