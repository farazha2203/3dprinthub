# کیت بازاستفاده زرین‌پال برای سایت‌های دیگر

نسخه مرجع آداپتر: `9133ee4df31abd67cce58ff4d866a9fe18a7dd5d`  
مخزن: `farazha2203/3dprinthub`  
وضعیت: آداپتر مشترک و تست آفلاین تأیید شده؛ فعال‌سازی واقعی Production این کیت نیست.

## این کیت چه چیزی می‌دهد؟

- کد مشترک ساخت Request، ساخت لینک پرداخت، Verify سروربه‌سرور، تبدیل IRT/IRR، timeout و تفسیر کدهای پاسخ: `shared/payment_gateways/`.
- قراردادهای مستقل از پروژه برای نتیجه Request/Verify و خطاها: `shared/payment_gateways/base.py`.
- نمونه اتصال Django همین سایت: `website/payment_gateways/registry.py` و callback/تسویه در `website/payment_services.py` و `store/phase50_store_gateway.py`.
- نمونه تنظیمات عمومی بدون اطلاعات پذیرنده: همین پوشه و فایل `.env.example`. شناسه پذیرنده در این نمونه وجود ندارد، چون از Admin وارد می‌شود.
- ماتریس پذیرش قابل کپی: `ACCEPTANCE_MATRIX_FA.csv`.

آداپتر مشترک خودش سفارش، مدل Payment، Callback URL، ledger، رسید یا تحویل محصول نمی‌سازد. هر سایت باید این اجزا را به مدل‌های خودش وصل کند؛ کد مالی سایت دیگر را جایگزین نکنید.

## تنظیمات این سایت کجاست؟

- از مرکز مدیریت، «تنظیمات سایت» ← «تنظیمات کامل درگاه زرین‌پال» را باز کنید؛ مسیر مستقیم: `/admin/website/sitesetting/payment-setup/` (دسترسی تغییر SiteSetting لازم است).
- نام/توضیح، Merchant ID، کف/سقف مبلغ، واحد پول، نرخ کارمزد نمایشی، فعال/پیش‌فرض و Sandbox از همین فرم ذخیره می‌شوند. Merchant ID با AES-GCM رمز‌شده در دیتابیس نگهداری می‌شود و فقط ماسک آن نمایش داده می‌شود؛ لازم نیست مالک مقدار را در فایل تنظیمات وارد کند.
- رمزنگاری به `SECRET_KEY` پایدار و پشتیبان‌گیری‌شده همین نصب وابسته است. تغییر آن بدون بازرمزنگاری قبلی، ذخیره‌شده را غیرقابل‌خواندن می‌کند. این کلید اصلی برنامه همچنان باید در تنظیمات امن زیرساخت باشد؛ Merchant ID در فایل نیاز نیست.
- Sandbox فعال پیش‌فرض است. فرم عادی Admin فعال‌سازی پرداخت واقعی را رد می‌کند؛ گردش مجزای فعال‌سازی Live هنوز ساخته نشده و این کیت مجوز پرداخت واقعی یا تغییر Production نیست.
- مقادیر environment تنها fallback سازگاری برای نصب‌های قدیمی است؛ برای تنظیم عادی درگاه از فرم ادمین استفاده کنید.

فرم معمولی فقط Sandbox را می‌پذیرد و حتی با غیرفعال‌بودن درگاه، ذخیره‌ی Sandbox خاموش را رد می‌کند؛ گردش مجزای Live هنوز ساخته نشده است.

### تطبیق فیلدهای تصویر با قابلیت فعلی

| فیلد تصویر سایت دیگر | وضعیت در 3DPrintHub |
|---|---|
| نام/توضیح درگاه | قابل‌تنظیم از فرم ادمین |
| حداقل/حداکثر مبلغ | هر دو در ادمین تنظیم و سمت سرور در Store و پرداخت خدمت بررسی می‌شوند؛ خالی‌گذاشتن سقف یعنی بدون سقف سفارشی |
| واحد پول | از ادمین (IRT یا IRR)؛ مبلغ و واحد تلاش پرداخت snapshot می‌شود |
| کارمزد درصدی | قابل‌تنظیم و صرفاً نمایشی/گزارشی؛ فعلاً مبلغ مشتری را تغییر نمی‌دهد |
| فعال/پیش‌فرض | از ادمین؛ انتخاب پیش‌فرض فروشگاه را مرتب می‌کند |
| Sandbox | از ادمین و پیش‌فرض روشن؛ Production با تأیید مدیر ارشد |
| شناسه پذیرنده | از ادمین، رمز‌شده در DB و ماسک‌شده در رابط |

نرخ کارمزد فعلاً فقط برای ثبت و گزارش نگهداری می‌شود و به مبلغ سفارش اعمال نمی‌شود. تغییر این رفتار نیازمند تصمیم روشن قیمت‌گذاری و آزمون‌های مالی است.

## نسخه‌ها و زیرساخت مرجع

نسخه‌های ثبت‌شده در `requirements.txt` همین منبع: Django 6.0.7، `requests` 2.34.2، PyMySQL 1.2.0 و python-dotenv 1.2.2. سایت مقصد ابتدا نسخه Python/Django و dependency lock خودش را بررسی کند؛ نسخه‌های پروژه را بی‌بررسی کپی یا ارتقا ندهد. آداپتر مشترک نیازمند `requests`; خواندن خودکار Django settings اختیاری است و فقط با ساخت `ZarinPalConfig.from_django_settings()` انجام می‌شود.

پیش‌نیازهای محیط: خروجی HTTPS/TLS به endpointهای پذیرفته‌شده توسط پذیرنده، callback عمومی HTTPS روی دامنه ثبت‌شده، secret store امن برنامه برای کلید رمزنگاری، clock/timeouts سالم، و پایگاه داده تراکنشی برای قفل/ثبت یک‌باره. Merchant ID را اپراتور از Admin همان سایت وارد می‌کند و سایت آن را رمز‌شده در storage سمت سرور نگه می‌دارد؛ آن را در فایل تنظیمات، Git، log یا رابط عمومی قرار ندهید. در 3DPrintHub پایگاه داده Production MySQL است؛ SQLite فقط برای رگرسیون محلی است و اثبات قفل همزمان Production نیست. برای Callback نیازی به بازکردن پورت ورودی تازه نیست؛ مسیر HTTPS موجود سایت استفاده می‌شود.

## راه‌اندازی در یک سایت Django دیگر

1. این مخزن را روی commit مرجع بالا pin کنید و کپی `shared/payment_gateways/` را در مسیر importable سایت قرار دهید. dependency `requests` را در lockfile همان سایت ثبت کنید.
2. در پنل مدیریت همان سایت، بخش «درگاه پرداخت» را به‌عنوان تنها مسیر ورود تنظیمات پذیرنده پیاده کنید. اپراتور باید Merchant ID، واحد پول، کف/سقف مبلغ، Sandbox و وضعیت مجاز درگاه را در فرم وب وارد کند؛ هیچ‌کدام از تنظیمات پذیرنده در فایل کد، `.env`، خط فرمان یا Git قرار نگیرد. مقدار Merchant ID هنگام ذخیره با کلید پایدار برنامه که فقط در secret store زیرساخت است رمز شود؛ رابط فقط وضعیت پیکربندی و ماسک کوتاه نشان دهد. فیلد خالی باید مقدار موجود را حفظ کند و پاک‌کردن نیازمند عمل صریح باشد. هر تلاش پرداخت باید snapshot رمز‌شده‌ی شناسه، محیط و واحد پول خودش را داشته باشد تا ویرایش بعدی تنظیمات Verify تلاش باز را عوض نکند.
3. فرم تنظیمات، مقدار بازشده را فقط در حافظه برنامه به آداپتر تحویل دهد؛ خود آداپتر نباید به فایل یا محیط وابسته باشد. هنگام چرخش کلید، کلید قبلی را تا تعیین‌تکلیف snapshotهای باز در fallback نگه دارید و همان Merchant ID را از Admin دوباره وارد کنید تا SiteSetting با کلید جاری رمز شود:

```python
from shared.payment_gateways.zarinpal import ZarinPalConfig, ZarinPalGateway

# مقدار merchant_id را از storage امن و رمز‌شده سرور بخوانید؛
# کاربر آن را در Admin وارد می‌کند، نه در فایل تنظیمات.
gateway = ZarinPalGateway(ZarinPalConfig(
    merchant_id=decrypted_admin_merchant_id,
    sandbox=admin_gateway_settings.sandbox,
    currency=admin_gateway_settings.currency,
    timeout=15,
))
```

4. ابتدا با یک سفارش/پیش‌فاکتور آزمایشی و مبلغ محاسبه‌شده در سرور یک Payment pending بسازید. پیش از تماس شبکه، Authority وجود ندارد؛ بعد از Request آن را همراه مبلغ/واحد/callback/وضعیت نگه دارید. timeout در Request را نتیجه نامعلوم حساب کنید؛ Request کورکورانه را تکرار نکنید.
5. فقط به callback با correlation معتبر و Authority ذخیره‌شده پاسخ دهید. `Status=OK` اثبات پرداخت نیست؛ Verify را از سرور، با همان amount/currency/merchant/environment snapshot‌شده‌ی تلاش اصلی انجام دهید.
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

در CI نیز همین unit/integration suites بدون Merchant ID و با requestهای mock اجرا شوند؛ تست‌ها نباید برای پیکربندی Admin به فایل یا متغیر محیطی تکیه کنند. Sandbox E2E جداگانه با Merchant آزمایشی قابل‌دورریختن که از فرم Admin وارد شده، DB جدا، callback قابل‌دسترسی از مرورگر و رسید/ledger/fulfillment ثبت‌شده انجام شود. خروجی test، SHA، نسخه Python/Django، محیط DB و warnings را ثبت کنید.

## توقف/موفقیت

موفقیت فقط وقتی اعلام شود که tests پاس، callback و server Verify دیده شوند، ref ثبت شده باشد، paid/receipt/ledger/fulfillment دقیقاً یک بار انجام شوند، Manual transfer سالم بماند، وضعیت unknown برای مشتری/مالی قابل پیگیری باشد و هیچ secret در Git/log/UI عمومی نباشد. Sandbox pass مساوی Production-ready یا مجوز charge واقعی نیست.
