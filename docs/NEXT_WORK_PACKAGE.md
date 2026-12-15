# Next Work Package — 3DPrintHub Final Delivery

تاریخ بازبینی: 2026-12-15
مرجع: [`FINAL_DELIVERY_PLAN.md`](FINAL_DELIVERY_PLAN.md)
وضعیت: `IN_PROGRESS`؛ وابستگی جاریِ استقرار: سهمیه دقیق cPanel و rollback reserve.

## بسته فعال: انتشار امن تنظیمات زرین‌پال از Admin

### هدف کاربر

مالک همه مقادیر پذیرنده/کسب‌وکار درگاه را از صفحه Admin مثل تصویر وارد و ذخیره کند؛ هیچ Merchant ID یا تنظیم کسب‌وکاری در فایل تنظیمات وارد نشود. رمز پایدار برنامه صرفاً وابستگی زیرساختی secret store است و اپراتور آن را در فرم درگاه وارد نمی‌کند.

### شواهد Candidate

- PR: [#84](https://github.com/farazha2203/3dprinthub/pull/84)
- Branch: `codex/zarinpal-sandbox-uat-status-20261214`
- آخرین SHA ثبت‌شده: `300ec6a23461695cd45c1276ba1f2000ef53e7c2`
- Admin Route: `/admin/website/sitesetting/payment-setup/`
- CI workflow: `.github/workflows/phase50-zarinpal-admin-ci.yml` — تازه افزوده شده؛ نتیجه‌ی GitHub هنوز تأیید نشده.
- Merchant ID در SiteSetting به‌صورت AES-GCM ذخیره می‌شود؛ مقدار خام در audit یا UI برگردانده نمی‌شود.
- Snapshot رمز‌شده برای تلاش پرداخت Store و خدمات، callback/Verify را از تغییرات بعدی Admin مستقل می‌کند.
- Sandbox از مسیر معمول Admin قابل خاموش‌کردن نیست و فعال‌سازی Live هنوز فرایند مستقل لازم دارد.
- شواهد قبلی روی commit کد `300ec6a`: پرداخت/Admin/Provider/Store برابر 60/60 PASS؛ Django check، migration drift و pip check PASS. workflow جدید باید همین مسیرها را روی Python 3.12 دوباره اجرا کند.

### اقدام‌های باقی‌مانده

1. دریافت quota معتبر cPanel؛ Host CLI ابزار `quota` ندارد و `df` برای سهمیه حساب کافی نیست. cPanel در مرورگر فعلی نشست ورود می‌خواهد.
2. حفظ تمام Backupها؛ هیچ حذف یا deploy تا عبور reserve و تأیید rollback انجام نشود.
3. گرفتن review/CI معتبر برای PR #84؛ فعلاً PR باز و Draft است و GitHub هیچ checkی گزارش نکرده.
4. Runner قدیمی A3 به baseline `ffacd85` و migration `store.0044` محدود است و برای این candidate مناسب نیست؛ پیش از deploy، Runner محدود و آزمون‌شده برای migrations `website.0031/0032` و `store.0045` بساز.
5. پس از گیت‌های مجاز، انتشار فقط از commit تأییدشده GitHub با Runner اختصاصی 3DPrintHub.
6. مرورگر Production: route، فرم، ذخیره masked، readiness، ایجاد تراکنش Sandbox، callback/Verify، رسید/ledger و fulfillment برای Store و Service.
7. Live غیرفعال بماند تا Sandbox پذیرفته شود و مجوز مستقل برای فعال‌سازی واقعی صادر و ثبت شود.

### محدوده و ایمنی

- تغییرهای مجاز: Candidate پرداخت/Admin و اسناد اجرایی مرتبط در همان worktree.
- دست‌نخورده: worktree اصلی و WIP مالک، مسیر Qt ویندوز محافظت‌شده و وابستگی‌هایش، داده مشتری/مالی Production، Merchant ID در هر فایل یا لاگ.
- تست: suiteهای پرداخت، Admin، Provider، Store؛ Django check، migration drift، dependency check و مرورگر واقعی پس از انتشار.
- Production: فقط read-only تا quota/backup/rollback و گیت انتشار تأیید شوند؛ بدون charge/refund و بدون فعال‌سازی Live.

## ادامه مأموریت

پس از بسته پرداخت، G0 تا G6 طبق Acceptance Matrix در `FINAL_DELIVERY_PLAN.md` ادامه یابد؛ مأموریت تا اثبات هر معیار و تعیین وضعیت دقیق Production باز می‌ماند.
