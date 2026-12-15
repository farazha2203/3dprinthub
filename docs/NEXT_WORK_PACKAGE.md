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
- آخرین SHA مستندات Candidate: `3aed5dd1bbcdef0bc95ce0859970f805e6e5602f` (کد/Runner: `8e2cdb8e64b1d005583b520ec7e33954f27e3a34`)
- Admin Route: `/admin/website/sitesetting/payment-setup/`
- CI workflow: `.github/workflows/phase50-zarinpal-admin-ci.yml` — روی SHA مستندات جاری `3aed5dd1` با 78 تست، check/migration/pip/diff، Runner allowlist/migration contract و Bash syntax موفق.
- Merchant ID در SiteSetting به‌صورت AES-GCM ذخیره می‌شود؛ مقدار خام در audit یا UI برگردانده نمی‌شود.
- Snapshot رمز‌شده برای تلاش پرداخت Store و خدمات، callback/Verify را از تغییرات بعدی Admin مستقل می‌کند.
- Sandbox از مسیر معمول Admin قابل خاموش‌کردن نیست و فعال‌سازی Live هنوز فرایند مستقل لازم دارد.
- PR #84 آماده review است؛ بازبینی مستقل محدود موردی نیافت، اما تأیید review در GitHub هنوز ثبت نشده و Sourcery به علت diff بزرگ از بررسی خودداری کرد.
- خوانش تازه UAPI از تونل اختصاصی: 29,138,944 بایت (27.79 MiB) آزاد؛ کمتر از reserve اولیه 48 MiB Runner. Production هنوز SHA `73087f04adff86a07aaaaf84c79cc0c357015227` است؛ آدرس فرم Admin هنوز به داشبورد برمی‌گردد. backupها حفظ شده‌اند و Runner اجرا نشده است.
- Runner دقیق و safety-contract test در SHA `8e2cdb8e` push شده و CI contract/Bash syntax موفق است: `scripts/host/phase50_zarinpal_admin_deploy.sh` و `scripts/host/test_phase50_zarinpal_admin_deploy.py`. Host migration/backup/restart/deploy هنوز انجام نشده است.

### اقدام‌های باقی‌مانده

1. تکمیل review GitHub برای PR #84؛ Sourcery رد کرده و بازبینی محدود مستقل موردی نیافته. هر finding تازه را برطرف کن.
2. تصمیم/ادغام PR #84 در شاخه release از GitHub فقط بعد از review و گیت‌های عملیاتی.
3. حفظ تمام Backupها؛ quota تازه پایین‌تر از reserve است (27.79 MiB آزاد)، هیچ backupی حذف و هیچ deployی انجام نشود. بررسی دوباره فقط با عبور UAPI از حداقل 48 MiB مجاز است.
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
