Last updated: 2026-12-07

# مكتبة pyhdfs للغة APL

مكتبة pyhdfs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyhdfs`.

## التثبيت

```
عمار مكتبة تحميل pyhdfs
```

أو من داخل مشروعك:

```apl
استورد pyhdfs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyhdfs`، فلازم تكون متسطبة:

```
pip install PyHDFS
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 56، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيهدفس_كونتينت_سوماري` | `pyhdfs.ContentSummary` | دالة |
| `بيهدفس_ملف_تشيكسوم` | `pyhdfs.FileChecksum` | دالة |
| `بيهدفس_ملف_ستاتوس` | `pyhdfs.FileStatus` | دالة |
| `بيهدفس_نوع_كوتا` | `pyhdfs.TypeQuota` | دالة |
| `بيهدفس_هدفس_DS_كوتا_يكسيديد_استثناء` | `pyhdfs.HdfsDSQuotaExceededException` | دالة |
| `بيهدفس_هدفس_IO_استثناء` | `pyhdfs.HdfsIOException` | دالة |
| `بيهدفس_هدفس_NS_كوتا_يكسيديد_استثناء` | `pyhdfs.HdfsNSQuotaExceededException` | دالة |
| `بيهدفس_هدفس_استثناء` | `pyhdfs.HdfsException` | دالة |
| `بيهدفس_هدفس_اكسيس_كونترول_استثناء` | `pyhdfs.HdfsAccessControlException` | دالة |
| `بيهدفس_هدفس_رونتيم_استثناء` | `pyhdfs.HdfsRuntimeException` | دالة |
| `بيهدفس_هدفس_ريتريابل_استثناء` | `pyhdfs.HdfsRetriableException` | دالة |
| `بيهدفس_هدفس_ريموت_استثناء` | `pyhdfs.HdfsRemoteException` | دالة |
| `بيهدفس_هدفس_ستاندبي_استثناء` | `pyhdfs.HdfsStandbyException` | دالة |
| `بيهدفس_هدفس_سنابشوت_استثناء` | `pyhdfs.HdfsSnapshotException` | دالة |
| `بيهدفس_هدفس_سيكوريتي_استثناء` | `pyhdfs.HdfsSecurityException` | دالة |
| `بيهدفس_هدفس_كلينت` | `pyhdfs.HdfsClient` | دالة |
| `بيهدفس_هدفس_كلينت_ألحق` | `pyhdfs.HdfsClient.append` | دالة |
| `بيهدفس_هدفس_كلينت_إنشاء` | `pyhdfs.HdfsClient.create` | دالة |
| `بيهدفس_هدفس_كلينت_إنشاء_سنابشوت` | `pyhdfs.HdfsClient.create_snapshot` | دالة |
| `بيهدفس_هدفس_كلينت_إنشاء_سيملينك` | `pyhdfs.HdfsClient.create_symlink` | دالة |
| `بيهدفس_هدفس_كلينت_احذف` | `pyhdfs.HdfsClient.delete` | دالة |
| `بيهدفس_هدفس_كلينت_احذف_سنابشوت` | `pyhdfs.HdfsClient.delete_snapshot` | دالة |
| `بيهدفس_هدفس_كلينت_احذف_كساتر` | `pyhdfs.HdfsClient.remove_xattr` | دالة |
| `بيهدفس_هدفس_كلينت_افتح` | `pyhdfs.HdfsClient.open` | دالة |
| `بيهدفس_هدفس_كلينت_انسخ_إلى_لوكال` | `pyhdfs.HdfsClient.copy_to_local` | دالة |
| `بيهدفس_هدفس_كلينت_انسخ_فروم_لوكال` | `pyhdfs.HdfsClient.copy_from_local` | دالة |
| `بيهدفس_هدفس_كلينت_جلب_اكتيف_نامينود` | `pyhdfs.HdfsClient.get_active_namenode` | دالة |
| `بيهدفس_هدفس_كلينت_جلب_كساترس` | `pyhdfs.HdfsClient.get_xattrs` | دالة |
| `بيهدفس_هدفس_كلينت_جلب_كونتينت_سوماري` | `pyhdfs.HdfsClient.get_content_summary` | دالة |
| `بيهدفس_هدفس_كلينت_جلب_ملف_تشيكسوم` | `pyhdfs.HdfsClient.get_file_checksum` | دالة |
| `بيهدفس_هدفس_كلينت_جلب_ملف_ستاتوس` | `pyhdfs.HdfsClient.get_file_status` | دالة |
| `بيهدفس_هدفس_كلينت_جلب_هوم_ديريكتوري` | `pyhdfs.HdfsClient.get_home_directory` | دالة |
| `بيهدفس_هدفس_كلينت_رينام` | `pyhdfs.HdfsClient.rename` | دالة |
| `بيهدفس_هدفس_كلينت_رينام_سنابشوت` | `pyhdfs.HdfsClient.rename_snapshot` | دالة |
| `بيهدفس_هدفس_كلينت_ضبط_بيرميسيون` | `pyhdfs.HdfsClient.set_permission` | دالة |
| `بيهدفس_هدفس_كلينت_ضبط_تيميس` | `pyhdfs.HdfsClient.set_times` | دالة |
| `بيهدفس_هدفس_كلينت_ضبط_ريبليكاتيون` | `pyhdfs.HdfsClient.set_replication` | دالة |
| `بيهدفس_هدفس_كلينت_ضبط_كساتر` | `pyhdfs.HdfsClient.set_xattr` | دالة |
| `بيهدفس_هدفس_كلينت_ضبط_ونير` | `pyhdfs.HdfsClient.set_owner` | دالة |
| `بيهدفس_هدفس_كلينت_قائمة_ستاتوس` | `pyhdfs.HdfsClient.list_status` | دالة |
| `بيهدفس_هدفس_كلينت_قائمة_كساترس` | `pyhdfs.HdfsClient.list_xattrs` | دالة |
| `بيهدفس_هدفس_كلينت_كونكات` | `pyhdfs.HdfsClient.concat` | دالة |
| `بيهدفس_هدفس_كلينت_ليستدير` | `pyhdfs.HdfsClient.listdir` | دالة |
| `بيهدفس_هدفس_كلينت_مكديرس` | `pyhdfs.HdfsClient.mkdirs` | دالة |
| `بيهدفس_هدفس_كلينت_والك` | `pyhdfs.HdfsClient.walk` | دالة |
| `بيهدفس_هدفس_كلينت_يكسيستس` | `pyhdfs.HdfsClient.exists` | دالة |
| `بيهدفس_هدفس_كوتا_يكسيديد_استثناء` | `pyhdfs.HdfsQuotaExceededException` | دالة |
| `بيهدفس_هدفس_مسار_هل_نوت_يمبتي_ديريكتوري_استثناء` | `pyhdfs.HdfsPathIsNotEmptyDirectoryException` | دالة |
| `بيهدفس_هدفس_ملف_الريدي_يكسيستس_استثناء` | `pyhdfs.HdfsFileAlreadyExistsException` | دالة |
| `بيهدفس_هدفس_ملف_نوت_فاوند_استثناء` | `pyhdfs.HdfsFileNotFoundException` | دالة |
| `بيهدفس_هدفس_نو_سيرفير_استثناء` | `pyhdfs.HdfsNoServerException` | دالة |
| `بيهدفس_هدفس_هادوب_يليجال_ارجومينت_استثناء` | `pyhdfs.HdfsHadoopIllegalArgumentException` | دالة |
| `بيهدفس_هدفس_هتب_استثناء` | `pyhdfs.HdfsHttpException` | دالة |
| `بيهدفس_هدفس_ونسوبورتيد_وبيراتيون_استثناء` | `pyhdfs.HdfsUnsupportedOperationException` | دالة |
| `بيهدفس_هدفس_يليجال_ارجومينت_استثناء` | `pyhdfs.HdfsIllegalArgumentException` | دالة |
| `بيهدفس_هدفس_ينفاليد_مسار_استثناء` | `pyhdfs.HdfsInvalidPathException` | دالة |
| `بيهدفس_افتراضي_PORT` | `pyhdfs.DEFAULT_PORT` | ثابت |
| `بيهدفس_ويبهدفس_PATH` | `pyhdfs.WEBHDFS_PATH` | ثابت |
