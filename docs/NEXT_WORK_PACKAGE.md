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
- آخرین SHA ثبت‌شده: `022b9a28ae02556a94b975343a39961e58fb325f`
- Admin Route: `/admin/website/sitesetting/payment-setup/`
- CI workflow: `.github/workflows/phase50-zarinpal-admin-ci.yml` — روی SHA بالا با 78 تست و check/migration/pip/diff موفق.
- Merchant ID در SiteSetting به‌صورت AES-GCM ذخیره می‌شود؛ مقدار خام در audit یا UI برگردانده نمی‌شود.
- Snapshot رمز‌شده برای تلاش پرداخت Store و خدمات، callback/Verify را از تغییرات بعدی Admin مستقل می‌کند.
- Sandbox از مسیر معمول Admin قابل خاموش‌کردن نیست و فعال‌سازی Live هنوز فرایند مستقل لازم دارد.
- PR #84 آماده review است؛ بازبینی مستقل محدود موردی نیافت، اما تأیید review در GitHub هنوز ثبت نشده و Sourcery به علت diff بزرگ از بررسی خودداری کرد.
- quota تازه UAPI: 29,151,232 بایت (~27.8 MiB) آزاد؛ کمتر از 48 MiB لازم. Production هنوز SHA `73087f04adff86a07aaaaf84c79cc0c357015227` است.
- Runner دقیق و safety-contract test اکنون در Worktree محلی‌اند: `scripts/host/phase50_zarinpal_admin_deploy.sh` و `scripts/host/test_phase50_zarinpal_admin_deploy.py`. Host migration/backup/restart/deploy هنوز انجام نشده است.

### اقدام‌های باقی‌مانده

1. بررسی Runner و پاس‌کردن safety-contract و Bash syntax در CI؛ یافته‌های بازبینی مستقل را اصلاح کن.
2. review مستقل/تصمیم GitHub برای PR #84 و ادغام آن در شاخه‌ی release فقط پس از تکمیل گیت‌ها.
3. حفظ تمام Backupها؛ quota فعلی پایین‌تر از reserve است (حدود 27.8 MiB آزاد)، هیچ backupی حذف و هیچ deployی انجام نشود.
4. پس از quota/reserve تازه، backup و rollback gate، انتشار از GitHub با تونل اختصاصی و Runner دقیق؛ Runner قدیمی A3 مناسب نیست.
5. مرورگر Production: route، فرم، ذخیره masked، readiness، تراکنش Sandbox، callback/Verify، رسید/ledger و fulfillment برای Store و Service.
6. Live غیرفعال بماند تا Sandbox پذیرفته شود و مجوز/فرایند مستقل فعال‌سازی واقعی کامل شود.

### محدوده و ایمنی

- تغییرهای مجاز: Candidate پرداخت/Admin و اسناد اجرایی مرتبط در همان worktree.
- دست‌نخورده: worktree اصلی و WIP مالک، مسیر Qt ویندوز محافظت‌شده و وابستگی‌هایش، داده مشتری/مالی Production، Merchant ID در هر فایل یا لاگ.
- تست: suiteهای پرداخت، Admin، Provider، Store؛ Django check، migration drift، dependency check و مرورگر واقعی پس از انتشار.
- Production: فقط read-only تا quota/backup/rollback و گیت انتشار تأیید شوند؛ بدون charge/refund و بدون فعال‌سازی Live.

## ادامه مأموریت

پس از بسته پرداخت، G0 تا G6 طبق Acceptance Matrix در `FINAL_DELIVERY_PLAN.md` ادامه یابد؛ مأموریت تا اثبات هر معیار و تعیین وضعیت دقیق Production باز می‌ماند.
