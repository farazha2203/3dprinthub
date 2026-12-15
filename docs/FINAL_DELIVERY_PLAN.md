# 3DPrintHub — برنامه تحویل نهایی

آخرین بازبینی: 2026-12-15
وضعیت کلی: `IN_PROGRESS`؛ محصول نهایی پذیرفته یا روی Production تأیید نشده است.

این سند برنامه اجرایی واحد G0 تا G6 است. شواهد Runtime و Production بر گزارش‌های قدیمی اولویت دارند؛ موارد تاریخی در `CURRENT_STATE.md` حذف نمی‌شوند.

## خط مبنا و محدودیت‌ها

- مخزن: `https://github.com/farazha2203/3dprinthub`
- شاخه کاری پرداخت: `codex/zarinpal-sandbox-uat-status-20261214`
- آخرین SHA مستندات Candidate: `a3709044e53f837e5f0d09d021c08d10c8588e78`; سورس و Runner در `8e2cdb8e64b1d005583b520ec7e33954f27e3a34` هستند.
- PR پرداخت: [#84](https://github.com/farazha2203/3dprinthub/pull/84)، باز و قابل ادغام از نظر Git؛ CI روی SHA `a3709044` سبز است. Sourcery به علت بزرگی diff بررسی نکرد؛ بازبینی مستقل محدود موردی نیافت اما تأیید GitHub ثبت نشده است. هیچ Merchant ID در فایل نوشته نمی‌شود؛ تنظیمات فقط از Admin وارد می‌شوند.
- مستندات مأموریت: PR #80 پس از مشخص‌شدن اینکه `AGENTS.md` آن بر پایه قدیمی است، بسته شد تا قواعد جاری main عقب نرود. چهار راهنمای مستندات به‌صورت انتخابی و با حفظ AGENTS جاری در [PR #86](https://github.com/farazha2203/3dprinthub/pull/86) روی `main` ثبت شده‌اند؛ PR #86 باز و بدون CI check است.
- Production، فقط‌خواندنی تأییدشده از تونل اختصاصی: `/home/sfkilvrs/3dprinthub`، شاخه `release/phase50-a2j-hero-20260915`، SHA `73087f04adff86a07aaaaf84c79cc0c357015227`؛ فایل ثبت‌نشده `stderr.log.20261214.gz` حفظ شود.
- رابط پنل تنظیم زرین‌پال در Candidate: `/admin/website/sitesetting/payment-setup/`. در Production هنوز این Route شناخته نمی‌شود و به `/admin/` برمی‌گردد؛ پس مالک فعلاً نمی‌تواند از آن استفاده کند.
- Merchant ID و تمام گزینه‌های کسب‌وکاری درگاه باید از فرم Admin وارد شوند و به‌صورت رمز‌شده در SiteSetting ذخیره شوند. این اطلاعات نباید در فایل پروژه، `.env`، Git، لاگ یا چت قرار گیرند. کلید رمزنگاری اصلی برنامه، `DJANGO_SECRET_KEY`، فقط یک راز زیرساختی در secret store است و کاربر آن را در فرم درگاه وارد نمی‌کند.
- مسیر Qt ویندوز و وابستگی‌های آن که مالک محافظت کرده خارج از دامنه این عملیات است؛ RDP نیز استفاده نمی‌شود. Worktree کثیف اصلی reset، clean یا stage نمی‌شود.
- فقط تونل اختصاصی 3DPrintHub مجاز است. هیچ تغییر Production تا اثبات سهمیه تازه، نسخه پشتیبان/rollback سالم و گیت‌های Runner انجام نشود. بررسی فعلی `df` فقط ظرفیت فایل‌سیستم را می‌سنجد و سهمیه cPanel نیست؛ ابزار `quota` روی Host نصب نیست. cPanel در مرورگر اکنون فرم ورود نشان می‌دهد؛ تا ورود مجاز، سهمیه فعلی تأیید نشده است. آخرین خوانش دقیق تاریخی حدود 27.8 MiB آزاد و کمتر از reserveهای 32/48 MiB بود.

## ماتریس G0–G6

| بخش | وضعیت | شواهد فعلی | کار لازم برای بستن |
|---|---|---|---|
| G0 — تطبیق خط مبنا | `IN_PROGRESS` | PR #84 روی شاخه مجزاست؛ Host روی `73087f04` است؛ راهنماهای PR #80 در Candidate تلفیق شده و owner precedence به `AGENTS.md` افزوده شد. PR #80 بسته و جانشین امن مستنداتی آن PR #86 روی `main` باز است. | CI/review و ادغام PR #86؛ manifest شاخه اصلی و Worktreeهای مالک با حفظ WIP؛ تعیین تکلیف PR #84 و lineage مقصد. |
| G1 — آمادگی استقرار | `BLOCKED` | تونل و Host identity سالم‌اند؛ quota UAPI تازه 2,068,000,768/2,097,152,000 bytes مصرف و 29,151,232 bytes (~27.8 MiB) آزاد نشان می‌دهد، کمتر از 48 MiB gate. Runner دقیق جدید pushed و CI آن سبز است؛ PR code review نهایی هنوز نیست. | quota/reserve معتبر، review، backup/rollback کامل و تمام preflightها. |
| G2 — پنل و Design System | `IN_PROGRESS` | تنظیمات زرین‌پال و Readiness در PR #84 ساخته شده؛ Production Route را نمی‌شناسد. مستندات UI/UX خوانده شده‌اند. | پس از استقرار، مرورگر دسکتاپ/موبایل، RTL، دسترسی، خطا/موفقیت، Wizardها، ناوبری و صفحات خطادار بررسی و اصلاح شوند. |
| G3 — فروش تا تحویل | `IN_PROGRESS` | Store و گردش سفارش خدمات/پیش‌فاکتور در کد موجودند؛ payment/receipt/fulfillment regression در Candidate پوشش دارد. | پذیرش end-to-end تازه برای هر دو مسیر با state واقعی و بررسی تولید، QC، ارسال، پنل مشتری و پرداخت دستی. |
| G4 — پرداخت و سلامت مالی | `IN_PROGRESS` | CI دقیق `022b9a28` شامل 78 تست و check/migration/pip/diff سبز است؛ Local Sandbox E2E قبلی Store و Service سبز است. Production هنوز فرم را ندارد و Live در فرم عادی بسته است. | review مستقل؛ انتشار امن؛ ورود Merchant فقط از Admin؛ Sandbox E2E با credential واردشده از Admin؛ رسید، دفتر و idempotency؛ Live فقط پس از مجوز مستقل. |
| G5 — SEO و عملکرد | `PLANNED` | الزام SEO-first و مستندات عمومی مشخص‌اند؛ ارزیابی جاری/معتبر این مأموریت ثبت نشده است. | audit صفحات عمومی/محصول، metadata/schema، crawl/privacy، mobile CWV و گزارش شواهد Lab/Field. |
| G6 — پذیرش نهایی | `PLANNED` | PRها و محیط Production هنوز هم‌SHA نیستند؛ Acceptance Matrix کامل نشده است. | اجرای Matrix پایین، تعیین نسخه Release و rollback، استقرار از GitHub و تأیید Production با SHA دقیق. |

## گیت‌های زرین‌پال

1. مسیر `/admin/website/sitesetting/payment-setup/` باید در Production با دسترسی مجاز باز شود.
2. مالک Merchant ID را فقط در فرم Admin وارد می‌کند؛ فیلد ذخیره‌شده دوباره مقدار خام را نشان نمی‌دهد.
3. Sandbox روشن بماند؛ فرم تنظیم معمولی اجازه خاموش‌کردن Sandbox یا فعال‌سازی Live نمی‌دهد.
4. checkout محصول و خدمت، callback، Verify سمت سرور، رسید، دفتر موجود و fulfillment دقیقاً یک‌بار در محیط آزمایشی اثبات شوند.
5. پرداخت کارت‌به‌کارت و مسیر بازبینی دستی حفظ شود و با Gateway attempt تداخل نکند.
6. هر timeout یا callback دیررس/تکراری وارد reconciliation شود و موجب پرداخت جعلی، اعتبار دوباره یا کاهش چندباره موجودی نشود.
7. وضعیت Production Live تا مجوز مستقل، `DISABLED` باقی بماند.

## ماتریس پذیرش G6

| معیار | وضعیت اکنون | مدرک لازم برای PASS |
|---|---|---|
| خرید محصول آماده از انتخاب تا تحویل | `BLOCKED` | Playwright روی Production یا محیط staging واقعی؛ سفارش، موجودی، پرداخت و ارسال هم‌خوان |
| سفارش اختصاصی چاپ از آپلود تا تحویل | `BLOCKED` | مالکیت فایل، quote، پذیرش، payment، تولید، QC و تحویل با رویداد/زمان واقعی |
| سفارش، تولید و کنترل کیفیت Admin | `BLOCKED` | گردش نقش‌محور و history واقعی، بدون داده نمایشی |
| پرداخت کارت‌به‌کارت | `NOT_VERIFIED` | ثبت رسید و بررسی اپراتور و عدم تداخل با پرداخت آنلاین |
| پرداخت Sandbox زرین‌پال | `BLOCKED` | credential واردشده از Admin و دو UAT مستقل Store و Service با Verify/receipt/ledger/fulfillment |
| گزارش مالی واقعی | `NOT_VERIFIED` | تطبیق دفتر با پرداخت‌های تأییدشده، بدون KPI ساختگی |
| ورود، RBAC و دسترسی فایل/سفارش | `NOT_VERIFIED` | تست نقش‌ها و دسترسی متقاطع کاربرها |
| Catalog Center و همگام‌سازی | `NOT_VERIFIED` | فقط QA از مسیر مجاز؛ مسیر Qt محافظت‌شده مالک دست‌نخورده بماند |
| جست‌وجو، فیلتر و media | `NOT_VERIFIED` | داده واقعی، فارسی‌سازی و نمایش رسانه در مرورگر |
| موبایل، RTL، دسترس‌پذیری | `NOT_VERIFIED` | مرورگر اندازه‌های هدف، keyboard/focus و contrast |
| SEO، schema و عملکرد | `NOT_VERIFIED` | crawl/metadata/schema و گزارش اندازه‌گیری واقعی |
| صفحات Admin و خطاهای 500 | `BLOCKED` | مرورگر Production در 2026-12-15 صفحات `/admin/website/payment/`، `/admin/website/paymentledgerentry/` و `/admin/website/sitesetting/` را باز کرد؛ خطای 500 دو صفحه پرداخت بازتولید نشد. فرم `/admin/website/sitesetting/payment-setup/` هنوز به داشبورد برمی‌گردد. برای بستن معیار کلی، همه URLهای گزارش‌شده باید فهرست و جداگانه بررسی شوند. |
| Migration و سلامت DB | `NOT_VERIFIED` | Host engine/identity، migration plan و سلامت schema با دسترسی read-only پیش از انتشار |
| Backup، rollback و quota | `BLOCKED` | سهمیه cPanel تازه و reserve Runner؛ checksum و integrity backup و rollback عملی |
| CI، Commit SHA، Production | `BLOCKED` | CI/review، release SHA، Runner مجاز و مرورگر روی همان SHA |

## ترتیب اجرای بعدی

1. تکمیل review GitHub برای PR #84؛ بازبینی مستقل محدود موردی نیافت اما Sourcery از این diff بزرگ review نکرد. ادغام PR #86 در `main` نیز مستقل دنبال شود.
2. رفع محدودیت quota/backup از راه مجاز؛ گزارش تازه فعلی 29,151,232 bytes آزاد است و هیچ backupی حذف نشود.
3. تکمیل و CI/review Runner اختصاصی برای Host SHA `73087f04...` و migrations Website `0031/0032` و Store `0045`؛ Runner قدیمی A3 برای این delta معتبر نیست.
4. پس از reserve quota و rollback کامل، انتشار فقط از commit تأییدشده GitHub از تونل اختصاصی.
5. بازکردن مسیر Admin زنده و ورود Merchant ID فقط در فرم؛ تأیید مقدار ماسک‌شده.
6. Sandbox UAT، سپس G2/G3/G5 و ماتریس G6؛ هر معیار فقط با شاهد Runtime به `PASS` تبدیل شود.
