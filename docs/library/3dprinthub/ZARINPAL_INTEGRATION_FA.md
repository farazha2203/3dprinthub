# زرین‌پال — مرجع توسعه امن برای 3D Print Hub
تاریخ: 2026-12-14 | دامنه: توسعه و پذیرش؛ نه فعال‌سازی یا پرداخت واقعی

> قرارداد اپراتوری جاری (2026-12-15): مالک Merchant ID و گزینه‌های درگاه را فقط در فرم Admin `/admin/website/sitesetting/payment-setup/` وارد می‌کند. نام متغیرهای محیطی و adapter fallback در پایین، برای شناسایی سازگاری تاریخی کد هستند و دستور ورود credential برای نصب جدید محسوب نمی‌شوند. مسیر Admin فعلاً در Candidate PR #84 است و هنوز در Production فعال نیست. کلید رمزنگاری اصلی برنامه از secret store زیرساخت می‌آید؛ Merchant ID در فایل قرار نمی‌گیرد.

## ۱. منابع و محدودیت اعتبارسنجی
- مستندات رسمی زرین‌پال: https://www.zarinpal.com/docs/ (صفحه رسمی یافت شد اما متن endpoint در این بررسی قابل بازیابی نبود؛ Worker باید قرارداد روز و امکانات پذیرنده را قبل از تغییر verify کند).
- SDK رسمی پایتون: https://github.com/ZarinPal/Zarinpal-Python-Sdk (README و examples/tests؛ Python >=3.12 طبق README؛ request/verify، fee، transaction، refund/reversal و sandbox در SDK معرفی شده‌اند. وجود قابلیت SDK به معنی مجوز پذیرنده نیست.)
- مستندات Django transaction: https://docs.djangoproject.com/en/6.0/topics/db/transactions/
- OWASP: https://cheatsheetseries.owasp.org/
- مرجع داخلی فعلی: docs/PHASE30_ONLINE_PAYMENT_GATEWAY_FA.md
- source: website/payment_gateways/zarinpal.py، base.py، registry.py، website/checks.py، config/settings.py، .env.production.example
- tests: website/test_phase30_online_payment.py و website/test_phase30_zarinpal_provider.py
- audit: website/management/commands/phase30_payment_audit.py
- مبنای مطالعه داخلی: 834ba6caa777727926be9e6d13f9562ac75518fc

ZarinPlus با زرین‌پال یکی فرض نشود. فقط منبع رسمی vendor و قرارداد فعلی terminal استفاده شود. SDK مرجع است؛ جایگزین requests موجود نیست مگر با دلیل، compatibility و تست.

## ۲. آنچه در سورس/سند موجود دیده شد
Adapter درخواست و verify، مبلغ integer تومان سایت، تبدیل IRT بدون ضریب یا IRR ×10، timeout و sandbox/production URL، پذیرش request code=100 با Authority و verify code=100/101 با ref_id در adapter. phase30 پرداخت بیعانه/full/balance و manual را توصیف می‌کند، callback_token، مالکیت، مبلغ محاسبه سمت سرور، event_key و gate فعال‌سازی دوبخشی؛ تست‌های mock برای واحد پول و code101 در مخزن موجودند. اجرای آنها، رفتار live و فعال بودن terminal در این نوبت تایید نشده. استرداد API واقعی طبق phase30 در آن فاز به پنل اضافه نشده بود؛ وضعیت فعلی دوباره بررسی شود.

تکمیل امنیتی فعلی: اگر Verify موفق پس از لغو سفارش خدماتی برگردد، callback مرجع را با `verify_state=verified_order_terminal` نگه می‌دارد و پرداخت را در حالت pending برای بررسی مالی می‌گذارد؛ سفارش لغوشده را فعال نمی‌کند و Ledger نمی‌سازد. Regression ایزوله برای این حالت افزوده شد.

## ۳. قرارداد endpoint فعلی در مخزن (نه ادعای تایید live)
| عملیات | Production default | Sandbox default |
|---|---|---|
| Request POST | https://api.zarinpal.com/pg/v4/payment/request.json | https://sandbox.zarinpal.com/pg/v4/payment/request.json |
| Verify POST | https://api.zarinpal.com/pg/v4/payment/verify.json | https://sandbox.zarinpal.com/pg/v4/payment/verify.json |
| Redirect StartPay | https://www.zarinpal.com/pg/StartPay/{authority} | https://sandbox.zarinpal.com/pg/StartPay/{authority} |

Request فعلی: merchant_id, amount, description, callback_url, currency و metadata اختیاری؛ verify فعلی: merchant_id, amount, authority, currency. مقادیر و الزامات را با vendor جاری و terminal تست کن. Callback از مرورگر untrusted است. Status OK تنها نشانه بازگشت است، نه پول قطعی. Verify از backend با snapshot مبلغ/واحد/authority/پذیرنده و محیط درست. Code 101 فقط با تطبیق قطعی همان attempt و reference، نه ثبت درآمد جدید. اگر ref_id یا پاسخ مورد انتظار مبهم بود وضعیت reconciliation/unknown و پیگیری انسانی؛ پرداخت موفق جعلی تولید نکن.

## ۴. تنظیمات و امنیت
تنظیمات عملیاتی پذیرنده شامل Merchant ID، محیط Sandbox، واحد پول، کف/سقف مبلغ و فعال/پیش‌فرض باید در فرم Admin وارد شود؛ برای اپراتور هیچ دستور ثبت این مقادیر در فایل یا `.env` وجود ندارد. نام‌های `PAYMENT_GATEWAY_HTTP_TIMEOUT`، `PAYMENT_GATEWAY_PENDING_TTL_MINUTES`، `PAYMENT_GATEWAY_VERIFY_LOCK_SECONDS` و `PAYMENT_GATEWAY_DESCRIPTION_PREFIX` فقط پارامترهای فنی نصب هستند. `PAYMENT_GATEWAY_ENABLED` و `PAYMENT_GATEWAY_PROVIDER` در تنظیمات سراسری فعلی با مدل کسب‌وکاری Admin ترکیب می‌شوند؛ تغییرشان روش واردکردن Merchant نیست. متغیرهای قدیمی `ZARINPAL_MERCHANT_ID`، `ZARINPAL_ACCESS_TOKEN`، `ZARINPAL_SANDBOX`، `ZARINPAL_CURRENCY` و URLهای محیط برای شناسایی سازگاری تاریخی کد ذکر شده‌اند، نه برای پیکربندی جدید پذیرنده؛ مسیر جدید Admin منبع تنظیمات کسب‌وکار است.
- Merchant ID فقط از Admin مجاز و در SiteSetting رمز‌شده ذخیره شود؛ نه فایل، Git، log، screenshot، chat یا UI سمت کاربر. `DJANGO_SECRET_KEY` و سایر اسرار زیرساخت فقط در secret store باقی بمانند.
- production HTTPS و callback domain مصوب؛ URLها و redirect allowlist vendor؛ عدم ارسال راز به URL دلخواه.
- مقدار پول مثبت، integer/Decimal و واحد واضح؛ snapshot دقیق provider amount و currency. تست 125000 تومان -> 125000 IRT یا 1250000 IRR.
- تغییر تنظیمات currency/terminal/environment نباید verify تلاش قبلی را به مقصد غلط ببرد؛ رفتار موجود audit و gap رفع شود. قطع فروش جدید مانع verify تلاش قبلی نشود.
- در staging sandbox و mock؛ sandbox credentials از vendor فعلی، نه حدس. عدم پرداخت واقعی/استرداد/تغییر production بدون مجوز.
- اطلاعات PAN کامل/CVV/OTP ذخیره نشود؛ masked data فقط در صورت نیاز و مجاز. response/error logging redacted. rate limit و authz/CSRF مناسب مسیرها؛ callback از طریق secret correlation و server verify، نه اعتماد به session/browser.

## ۵. چرخه، concurrency و دفتر مالی
1. کاربر مجاز روی quote تاییدشده نوع پرداخت را انتخاب کند؛ backend amount/outstanding را محاسبه و با کنترل concurrent attempt رزرو کند.
2. attempt واحد با شناسه داخلی، وضعیت، زمان، snapshot مبلغ و quote revision، provider و correlation ثبت شود؛ request timeout ممکن است نتیجه نامعلوم باشد؛ retry کورکورانه که charge تکراری بسازد ممنوع.
3. authority دریافت و ذخیره؛ redirect محدود به host معتبر. برگشت یا cancel UI صریح؛ callback تکراری/همزمان و دیرهنگام را مدیریت کن.
4. lock/unique constraints + transaction.atomic برای ثبت نتیجه و ledger event یک‌بار؛ network call طولانی در transaction قفل‌کننده انجام نشود مگر طراحی مستدل. بررسی crash between verify and commit و retry idempotency.
5. payment ledger entry، quote balance، سفارش و notification از واحد business service موجود و on_commit در صورت سازگاری. موفقیت تنها از verify معتبر یا مسیر پرداخت دستی مصوب؛ manual receipt با وضعیت مستقل.
6. reconciliation: pending/unknown، verify retry bounded/backoff، stale lock recovery، provider ref و اختلاف مبلغ، وضعیت refund/settlement؛ موارد حل‌نشده در queue مالی با علت و اقدام بعدی. expiry محلی به معنی عدم پرداخت قطعی نیست.
7. refund/reversal: فقط در صورت قابلیت تاییدشده terminal و مجوز مدیر مالی، دلیل، سقف بازپرداخت، idempotency، ثبت ledger اصلاحی و وضعیت pending/confirmed؛ حذف سند اصلی ممنوع. fee و settlement bank جدا از مبلغ فروش؛ سیاست واحد/کارمزد/مالیات را مالک تعیین کند.

## ۶. UX ویزارد زرین‌پال
۱) انتخاب provider و محیط؛ ۲) پیکربندی امن پذیرنده (فقط وضعیت تنظیم‌شده/نشده نشان بده)؛ ۳) واحد مبلغ و callback URL همراه preview؛ ۴) check config بدون ایجاد پول واقعی؛ ۵) sandbox test با receipt و وضعیت verify؛ ۶) readiness/audit و نمایش pending; ۷) فعال‌سازی production فقط با تایید مجاز مستقل و dual gate موجود. پیام خطا فارسی و عملی، retry مجاز، شماره پیگیری در صورت تایید، عدم نمایش خطاهای حساس. پرداخت نامعلوم را به عنوان ناموفق قطعی نمایش نده؛ مسیر پیگیری و برگشت به سفارش بده.

## ۷. ماتریس پذیرش (همه با داده آزمایشی)
- request 100+authority؛ خطا، timeout، JSON نامعتبر، 4xx/5xx؛ redirect/host mismatch.
- IRT/IRR، مبلغ صفر/منفی، دستکاری amount، quote revision، مالکیت مشتری.
- verify 100، 101 با همان ref، ref/authority/token mismatch، cancel، status جعلی، callback refresh/concurrency، crash/retry، late callback، تغییر config در میانه پرداخت.
- deposit/full/balance، manual+online، overlap، مبلغ بیش از مانده، refund جزئی/کامل فقط اگر مجاز.
- invariant: هر دریافت معتبر دقیقاً یک ledger event، مانده از روی مبالغ تاییدشده، هیچ درآمد تکراری. گزارش و reconciliation مطابق source.
- disable new payments while pending verify remains usable.
- اجرای tests فعلی phase30 و تست integration و مرورگر در staging. سپس با دستور موجود python manage.py phase30_payment_audit و در محیط مناسب --strict، python manage.py check --deploy، deployment_readiness_check --strict طبق قوانین repo؛ خروجی واقعی و blocker را ثبت کن.
- live test با مبلغ واقعی نیازمند مجوز جداگانه است. در این سند هیچ live test انجام نشده.

مرجع رسمی ناقص/غیرقابل دسترس = VERIFY_REQUIRED، نه اجازه حدس endpoint یا کد خطا. قبل از release قرارداد جاری، currency، sandbox، refund/fee و پذیرنده مستند و تایید شوند.


## کیت بازاستفاده چندسایتی — 2026-12-15

- راهنمای کامل پذیرش و انتقال به Django سایت دیگر: `docs/integrations/zarinpal/README_FA.md`.
- نمونه Environment در `docs/integrations/zarinpal/.env.example` فقط الگوی عمومی/تاریخی است؛ Merchant ID و گزینه‌های کسب‌وکاری را از Admin وارد کنید.
- ماتریس تست/پذیرش: `docs/integrations/zarinpal/ACCEPTANCE_MATRIX_FA.csv`.
- کد provider مستقل از business model سایت: `shared/payment_gateways/`; `website/payment_gateways/` فقط alias سازگاری موجود را نگه می‌دارد.
- هدف راهنما جلوگیری از تکرار کشف/پیاده‌سازی provider است؛ مدل سفارش، Callback ownership، receipt، Ledger و fulfillment باید به business model هر سایت جداگانه وصل و تست شود.
- تست بازآزمایی فعلی بعد از raceهای Payment/Order: مجموعهٔ متمرکز پرداخت/Admin/Store برابر 56/56 PASS در Django 6.0.7 و SQLite درون‌حافظه‌ای. Production و تراکنش واقعی تغییری نکرده‌اند.
- صفحه رسمی زرین‌پال در fetch روز 2026-12-15 متن قابل خواندن نداد؛ endpoint، Sandbox، currency و codeها برای استفادهٔ تازه باید از قرارداد رسمی/پنل پذیرنده دوباره تأیید شوند.

## Admin credential entry and attempt binding (2026-12-15)
Merchant ID is entered and managed through `/admin/website/sitesetting/payment-setup/`; do not ask the owner to place it in source or configuration files. SiteSetting stores AES-GCM ciphertext and the UI masks the value. Each new service and Store attempt stores its own encrypted Merchant ID, Sandbox flag, and currency snapshot; callback and operator Verify use this snapshot to avoid routing an in-flight payment after an Admin edit. The regular settings form refuses enabling live payments. A separate authorized live activation workflow remains outstanding. Legacy attempts without a snapshot temporarily use current configured settings for compatibility; do not extend that fallback to newly created attempts.

Key rotation: keep the current Django `SECRET_KEY` in the protected secret store. For planned rotation, configure the prior key in `SECRET_KEY_FALLBACKS`, rotate so new ciphertext uses the new current key, re-enter the same Merchant ID in the Admin field to re-encrypt SiteSetting, and remove the old fallback only after all pending encrypted attempt snapshots have settled or been safely reconciled. Admin audit records changed field names, never credential values. The regular setup form rejects Sandbox-off saves; Live activation belongs to a separately implemented and accepted flow.
