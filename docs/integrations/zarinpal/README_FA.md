# کیت بازاستفاده زرین‌پال برای سایت‌های دیگر

نسخه مرجع آداپتر: `9133ee4df31abd67cce58ff4d866a9fe18a7dd5d`  
مخزن: `farazha2203/3dprinthub`  
وضعیت: آداپتر مشترک و تست آفلاین تأیید شده؛ فعال‌سازی واقعی Production این کیت نیست.

## این کیت چه چیزی می‌دهد؟

- کد مشترک ساخت Request، ساخت لینک پرداخت، Verify سروربه‌سرور، تبدیل IRT/IRR، timeout و تفسیر کدهای پاسخ: `shared/payment_gateways/`.
- قراردادهای مستقل از پروژه برای نتیجه Request/Verify و خطاها: `shared/payment_gateways/base.py`.
- نمونه اتصال Django همین سایت: `website/payment_gateways/registry.py` و callback/تسویه در `website/payment_services.py` و `store/phase50_store_gateway.py`.
- نمونه تنظیمات بدون هیچ کلید واقعی: همین پوشه و فایل `.env.example`.
- ماتریس پذیرش قابل کپی: `ACCEPTANCE_MATRIX_FA.csv`.

آداپتر مشترک خودش سفارش، مدل Payment، Callback URL، ledger، رسید یا تحویل محصول نمی‌سازد. هر سایت باید این اجزا را به مدل‌های خودش وصل کند؛ کد مالی سایت دیگر را جایگزین نکنید.

## تنظیمات این سایت کجاست؟

- صفحه آمادگی و راهنمای پرداخت: `/admin/website/payment/`
- تنظیمات فروشگاه/عنوان و حداقل مبلغ: `/admin/website/sitesetting/` (دسترسی ادمین لازم است).
- `Merchant ID`، محیط Sandbox/Production، واحد پول و timeout از متغیرهای محیط سرور خوانده می‌شوند؛ مقدار محرمانه عمداً در فرم وب/دیتابیس ذخیره نمی‌شود. نمونه متغیرهای مجاز در `.env.example` است.

### تطبیق فیلدهای تصویر با قابلیت فعلی

| فیلد تصویر سایت دیگر | وضعیت در 3DPrintHub |
|---|---|
| نام/توضیح درگاه | عنوان نمایشی و متن راهنمای تنظیمات سایت؛ متن تراکنش در کد سرور |
| حداقل مبلغ | تنظیم حداقل پرداخت آنلاین در SiteSetting |
| حداکثر مبلغ | در حال حاضر تنظیم جداگانه ندارد؛ باید در policy کسب‌وکار هر سایت افزوده و تست شود |
| واحد پول | `ZARINPAL_CURRENCY=IRT` یا `IRR` در environment؛ مبلغ هر تلاش در Payment snapshot می‌شود |
| کارمزد درصدی | کارمزد زرین‌پال به سفارش اضافه نمی‌شود؛ API fee با هزینه فروش/سود یکی نیست و نباید بی‌تصمیم تجاری به مشتری منتقل شود |
| فعال/پیش‌فرض | سوییچ محیط + سوییچ SiteSetting؛ provider پیش‌فرض از تنظیم محیط خوانده می‌شود |
| Sandbox | فقط environment؛ جداسازی Merchant/Authority آزمایشی از Production الزامی است |
| شناسه پذیرنده | secret سرور، فقط وضعیت «تنظیم شده/نشده» در صفحه آمادگی |

حداکثر مبلغ و درصد کارمزد در این نسخه پیاده نشده‌اند؛ نمایش‌شان به‌عنوان قابلیت موجود صحیح نیست. در سایت مقصد فقط با policy روشن، اعتبارسنجی سمت سرور و تست سقف/کارمزد اضافه شوند.

## نسخه‌ها و زیرساخت مرجع

نسخه‌های ثبت‌شده در `requirements.txt` همین منبع: Django 6.0.7، `requests` 2.34.2، PyMySQL 1.2.0 و python-dotenv 1.2.2. سایت مقصد ابتدا نسخه Python/Django و dependency lock خودش را بررسی کند؛ نسخه‌های پروژه را بی‌بررسی کپی یا ارتقا ندهد. آداپتر مشترک نیازمند `requests`; خواندن خودکار Django settings اختیاری است و فقط با ساخت `ZarinPalConfig.from_django_settings()` انجام می‌شود.

پیش‌نیازهای محیط: خروجی HTTPS/TLS به endpointهای پذیرفته‌شده توسط پذیرنده، callback عمومی HTTPS روی دامنه ثبت‌شده، Host secret store یا فایل environment با دسترسی محدود، clock/timeouts سالم، و پایگاه داده تراکنشی برای قفل/ثبت یک‌باره. در 3DPrintHub پایگاه داده Production MySQL است؛ SQLite فقط برای رگرسیون محلی است و اثبات قفل همزمان Production نیست. برای Callback نیازی به بازکردن پورت ورودی تازه نیست؛ مسیر HTTPS موجود سایت استفاده می‌شود.

## راه‌اندازی در یک سایت Django دیگر

1. این مخزن را روی commit مرجع بالا pin کنید و کپی `shared/payment_gateways/` را در مسیر importable سایت قرار دهید. dependency `requests` را در lockfile همان سایت ثبت کنید.
2. Merchant ID را فقط از secret manager/environment بخوانید؛ `.env.example` را برای نام‌گذاری به‌کار ببرید و آن را با مقدار واقعی پر یا commit نکنید.
3. به‌جای اتکای اجباری به Django settings، config صریح بسازید:

```python
import os
from shared.payment_gateways.zarinpal import ZarinPalConfig, ZarinPalGateway

gateway = ZarinPalGateway(ZarinPalConfig(
    merchant_id=os.environ["ZARINPAL_MERCHANT_ID"],
    sandbox=os.environ.get("ZARINPAL_SANDBOX", "1").lower() in {"1", "true", "yes"},
    currency=os.environ.get("ZARINPAL_CURRENCY", "IRT"),
    timeout=int(os.environ.get("PAYMENT_GATEWAY_HTTP_TIMEOUT", "15")),
))
```

4. ابتدا با یک سفارش/پیش‌فاکتور آزمایشی و مبلغ محاسبه‌شده در سرور یک Payment pending بسازید. قبل از تماس شبکه، Authority وجود ندارد؛ بعد از Request آن را همراه مبلغ/واحد/callback/وضعیت نگه دارید. timeout در Request را نتیجه نامعلوم حساب کنید؛ Request کورکورانه را تکرار نکنید.
5. فقط به callback با correlation معتبر و Authority ذخیره‌شده پاسخ دهید. `Status=OK` اثبات پرداخت نیست؛ Verify را از سرور، با همان amount/currency/merchant/environment تلاش اصلی انجام دهید.
6. Payment، رسید/مرجع، Ledger و تحویل را در یک business service idempotent متناسب با مدل‌های همان سایت ثبت کنید. عملیات ایمیل/اعلان بعد از commit اجرا شود. Retry یا callback تکراری نباید برداشت/ledger/تحویل دوم بسازد.
7. برای یک نمونه عملی Django، مسیرهای همین سایت در بخش «این کیت چه چیزی می‌دهد؟» را بخوانید و آنها را با معماری/سیاست مالی سایت مقصد تطبیق دهید؛ فایل‌های Admin/Store را کورکورانه کپی نکنید.
8. قبل از Production، تمام acceptance rows را روی Sandbox/test DB اجرا و کد callback را در browser واقعی همان staging بازبینی کنید. هیچ test واقعی/استرداد/live activation با این کیت مجاز نمی‌شود.

برای Flask/FastAPI/PHP/Node.js از همان قرارداد Request/Callback/Verify و CSV استفاده کنید اما adapter هم‌زبان و تست‌شدهٔ همان stack بسازید؛ ماژول Python را در آن stack ادغام‌پذیر فرض نکنید.

## قرارداد پاسخ در آداپتر فعلی

| مرحله | شرط ثبت/ادامه | رفتار امن در غیر این صورت |
|---|---|---|
| Request | `data.code=100` و Authority غیرخالی | خطا؛ checkout URL ساخته/نمایش داده نشود |
| Callback | Status/Authority/token دقیق و متعلق به Payment | Verify انجام نشود یا نتیجه در حالت fail/reconciliation بماند |
| Verify | `data.code` برابر 100 یا 101 و `ref_id` موجود | هیچ پرداخت/تحویل موفق ثبت نشود |
| Timeout/پاسخ مبهم | نتیجه نامعلوم | attempt pending؛ reconciliation؛ charge تازه ممنوع تا تعیین تکلیف |
| Callback تکراری | ref/authority همان attempt | فقط همان نتیجه؛ ledger و fulfillment دقیقاً یک‌بار |

قرارداد رسمی زرین‌پال می‌تواند تغییر کند؛ صفحه رسمی در بررسی 2026-12-15 برای crawler متن قابل خواندن نداد. پیش از هر مصرف جدید endpoint، فیلدهای payload، currency، Sandbox و codes را در [مستندات رسمی](https://www.zarinpal.com/docs/) و پنل همان پذیرنده بررسی کنید. SDK رسمی [ZarinPal Python SDK](https://github.com/ZarinPal/Zarinpal-Python-Sdk) مرجع کمکی است؛ تغییر API را از مستندات جاری تأیید کنید.

## فرمان‌های بررسی در همین مخزن

از ریشه مخزن و یک محیط تست با Merchant ID واقعی خالی اجرا کنید؛ Django test runner یک پایگاه آزمایشی می‌سازد. `DB_NAME` واقعی Production را در محیط تست export نکنید.

```powershell
$env:DJANGO_DEBUG = '1'
python manage.py test website.test_phase30_zarinpal_provider --verbosity 2
python manage.py test website.test_phase30_online_payment store.test_phase50_store_gateway store.tests.StoreCheckoutTests --verbosity 1
python manage.py check
python manage.py makemigrations --check --dry-run
```

در CI نیز همین unit/integration suites با `ZARINPAL_MERCHANT_ID` خالی و requestهای mock اجرا شوند. Sandbox E2E جداگانه با Merchant آزمایشی قابل‌دورریختن، DB جدا، callback قابل دسترس browser و رسید/ledger/fulfillment ثبت‌شده انجام شود. خروجی test، SHA، نسخه Python/Django، محیط DB و warnings را ثبت کنید.

## توقف/موفقیت

موفقیت فقط وقتی اعلام شود که tests پاس، callback و server Verify دیده شوند، ref ثبت شده باشد، paid/receipt/ledger/fulfillment دقیقاً یک بار انجام شوند، Manual transfer سالم بماند، وضعیت unknown برای مشتری/مالی قابل پیگیری باشد و هیچ secret در Git/log/UI عمومی نباشد. Sandbox pass مساوی Production-ready یا مجوز charge واقعی نیست.
