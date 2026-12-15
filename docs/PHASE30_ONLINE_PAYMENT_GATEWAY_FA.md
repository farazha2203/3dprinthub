# فاز ۳۰ — پرداخت آنلاین امن پیش‌فاکتور

> وضعیت فعلی فروشگاه: اتصال زرین‌پال به Checkout محصولات فروشگاهی در `docs/phases/PHASE50_A3_STORE_ONLINE_PAYMENT.md` ثبت شده است. این مسیر از `StorePayment` استفاده می‌کند و دفتر `PaymentLedgerEntry` پیش‌فاکتور را تغییر نمی‌دهد. فعال‌سازی تراکنش واقعی نیازمند مجوز عملیاتی مستقل و UAT پذیرنده است.

> به‌روزرسانی 2026-12-15: Merchant ID و تنظیمات از فرم Admin `/admin/website/sitesetting/payment-setup/` وارد می‌شوند و در پیاده‌سازی PR #84 رمز‌شده ذخیره می‌شوند؛ مقدار را در `.env` یا فایل دیگری وارد نکنید. این فرم هنوز در Production منتشر نشده و مسیر فعلی سایت به داشبورد برمی‌گردد. گردش مجزای فعال‌سازی Live نیز هنوز پیاده‌سازی نشده است.

> تأکید مالک: تمام مقادیر پذیرنده و کسب‌وکاری زرین‌پال را فقط در فرم پنل Admin وارد کنید؛ نیازی به ثبت Merchant ID، ارز، Sandbox یا محدودیت مبلغ در فایل ندارید. `SECRET_KEY` فقط راز زیرساختی رمزنگاری است و در فرم تنظیم پذیرنده وارد نمی‌شود.

## هدف

این فاز پرداخت آنلاین بیعانه، کل مبلغ و مانده پیش‌فاکتور را به جریان فعلی کارت‌به‌کارت اضافه می‌کند. پرداخت دستی حذف نشده و اپراتور همچنان می‌تواند رسید بانکی را بررسی کند.

## اصول امنیتی

- شروع پرداخت فقط برای مشتری مالک پیش‌فاکتور و پس از ورود انجام می‌شود.
- مبلغ از سمت مرورگر پذیرفته نمی‌شود؛ سرور آن را دوباره از پیش‌فاکتور محاسبه می‌کند.
- Callback دارای `callback_token` تصادفی و مستقل از شماره سفارش است.
- Authority بازگشتی باید دقیقاً با Authority ذخیره‌شده برابر باشد.
- موفقیت فقط پس از Verify سروربه‌سرور ثبت می‌شود.
- خطای موقت Verify وضعیت را pending نگه می‌دارد و retry کنترل‌شده مجاز است؛ Verify ناموفق هیچ دریافت یا Ledger ایجاد نمی‌کند.
- Refresh یا Callback تکراری ثبت مالی دوم ایجاد نمی‌کند.
- اگر Verify موفق پس از لغو سفارش برگردد، مرجع درگاه برای reconciliation نگهداری می‌شود؛ پرداخت و سفارش خودکار نهایی نمی‌شوند و Ledger ساخته نمی‌شود.
- پرداخت آنلاین از پنل ادمین قابل تأیید دستی نیست.
- Merchant ID از صفحه «تنظیمات کامل درگاه زرین‌پال» در ادمین وارد و رمز‌شده در دیتابیس نگهداری می‌شود؛ لازم نیست مالک آن را در فایل وارد کند. `SECRET_KEY` پایدار برنامه همچنان باید در secret store زیرساخت بماند. Environment فقط مسیر سازگاری قدیمی است.
- دفتر مالی با `event_key` یکتا ساخته می‌شود و از پنل قابل ویرایش یا حذف نیست.

## حالت‌های پرداخت

- `deposit`: پرداخت بیعانه
- `full`: پرداخت کل مبلغ
- `balance`: تسویه مانده

مبلغ قابل پرداخت از مجموع پرداخت‌های موفق و پرداخت‌های در انتظار/Verify کم می‌شود. کاربر نمی‌تواند مبلغ را با DevTools تغییر دهد.

## تنظیمات عملیاتی

Merchant ID و همه تنظیمات کسب‌وکاری را فقط در فرم ادمین `/admin/website/sitesetting/payment-setup/` وارد کنید؛ مقدارشان را در فایل `.env` یا فایل دیگری ننویسید. بلوک env زیر صرفاً نمونه پارامترهای فنی اتصال است و فیلدهای فرم درگاه را جایگزین نمی‌کند. `SECRET_KEY` باید پایدار و در secret store بماند؛ این راز زیرساختی را مالک در فرم درگاه وارد نمی‌کند. هنگام چرخش برنامه‌ریزی‌شده، کلید قبلی را موقتاً در `SECRET_KEY_FALLBACKS` نگه دارید، همان Merchant ID را دوباره از فرم ادمین وارد کنید تا با کلید جاری رمزگذاری شود، و کلید قبلی را فقط پس از تعیین‌تکلیف snapshot همه تلاش‌های پرداخت باز از fallback حذف کنید. فرم عادی اجازه ذخیره Sandbox خاموش را نمی‌دهد؛ مسیر Live جداگانه هنوز باید پیاده‌سازی و پذیرش شود.

```env
# نمونه قدیمی پارامترهای فنی؛ تنظیم پذیرنده فقط از Admin انجام می‌شود.
PAYMENT_GATEWAY_HTTP_TIMEOUT=15
PAYMENT_GATEWAY_PENDING_TTL_MINUTES=30
PAYMENT_GATEWAY_VERIFY_LOCK_SECONDS=60
PAYMENT_GATEWAY_DESCRIPTION_PREFIX=3DPrintHub
```

در فرم ادمین Sandbox را روشن نگه دارید و واحد پذیرنده را انتخاب کنید. اگر پذیرنده مبلغ را به ریال دریافت می‌کند، `IRR` انتخاب شود؛ سیستم مبلغ تومان سایت را هنگام ارسال به درگاه در ۱۰ ضرب می‌کند. متغیرهای قدیمی Merchant/enablement فقط برای سازگاری نصب قبلی هستند.

## فعال‌سازی در پنل

در پنل مدیریت، «تنظیمات سایت» ← «تنظیمات کامل درگاه زرین‌پال» را باز کنید. نام و توضیح، Merchant ID، کف/سقف مبلغ، واحد، کارمزد نمایشی، فعال/پیش‌فرض و Sandbox در همان فرم هستند. Merchant ID رمز‌شده ذخیره می‌شود؛ فرم مقدار قبلی را دوباره نشان نمی‌دهد و با خالی‌گذاشتن فیلد حفظ می‌کند. برای حذف، گزینه حذف شناسه ذخیره‌شده را انتخاب کنید. نرخ کارمزد فعلاً فقط نمایشی/گزارشی است و به مبلغ مشتری اعمال نمی‌شود.

پیش از استفاده، هم آزمون Sandbox و هم کنترل callback/Verify/رسید/دفتر/تحویل را انجام دهید. ذخیره تنظیمات واقعی در این صفحه به‌تنهایی مجوز اجرای پرداخت واقعی یا فعال‌سازی Production نیست.

## نصب ویندوز

```powershell
cd D:\projects\3DPrintHub
Set-ExecutionPolicy -Scope Process Bypass
& ".\APPLY_PHASE30.ps1"
```

یادداشت تاریخی: مسیر نصب ویندوز بالا از گردش فعلی تحویل محصول خارج است و برای نصب/به‌روزرسانی استفاده نشود؛ تغییر پروژه فقط طبق گردش GitHub-first و مسیر فعال مستندشده انجام می‌شود.

## استقرار سرور

این دستورهای تاریخیِ استقرار مستقیم منسوخ‌اند و برای گردش استقرار فعلی استفاده نشوند. Merchant ID را به `.env` اضافه نکنید. انتشار فقط از مسیر GitHub و Runner مجاز پروژه انجام می‌شود؛ پیش از آن سهمیه، backup/rollback و گیت‌های جاری را بررسی کنید.

```bash
cd /path/to/3dprinthub
bash APPLY_PHASE30_SERVER.sh /path/to/3dprinthub
```

این دستور تاریخی است و برای استقرار فعلی اجرا نشود. انتشار فقط با Runner مجاز پروژه از GitHub صورت می‌گیرد. راه‌اندازی دستی Web/Worker/Redis با این سند مجاز یا لازم نیست.

## ترتیب تست Sandbox

1. `PAYMENT_GATEWAY_ENABLED=1` و `ZARINPAL_SANDBOX=1` را در محیط Staging تنظیم کنید.
2. در پنل تنظیمات سایت، درگاه آنلاین را فعال کنید.
3. یک پیش‌فاکتور کم‌مبلغ بسازید و تأیید کنید.
4. پرداخت بیعانه را شروع کنید.
5. بررسی کنید Authority در پنل پرداخت ذخیره شده است.
6. بعد از بازگشت، وضعیت باید `paid` و کد پیگیری ثبت شده باشد.
7. همان Callback را دوباره باز کنید؛ تعداد Ledger نباید بیشتر شود.
8. `python manage.py phase30_payment_audit` را اجرا کنید.

## Audit

```bash
python manage.py phase30_payment_audit
```

برای بررسی سخت‌گیرانه Production:

```bash
python manage.py phase30_payment_audit --strict
python manage.py check --deploy
python manage.py deployment_readiness_check --strict
```

## بازگشت و Verify پس از غیرفعال‌شدن درگاه

اگر بعد از شروع پرداخت، اپراتور سوییچ فروش را خاموش کند، Callback تلاش قبلی همچنان Verify می‌شود. این کار برای جلوگیری از بلاتکلیف ماندن پول مشتری ضروری است؛ فقط شروع پرداخت جدید متوقف می‌شود.

## استرداد وجه

مدل Ledger نوع `refund` را پشتیبانی می‌کند، اما فراخوانی واقعی API استرداد در این فاز عمداً به پنل اضافه نشده است. استرداد به سطح دسترسی مالی، Access Token، ثبت دلیل و کنترل دو مرحله‌ای نیاز دارد و در فاز امنیت/مالی تکمیل می‌شود.


### Settlement race guard — 2026-12-15

Order terminal state is checked again inside the final Quote/Payment settlement transaction, after provider Verify. This closes the race where cancellation commits after callback validation but before payment finalization. A verified reference is retained for Finance reconciliation; Payment remains pending, no ledger credit is created, and the cancelled/refunded Order remains terminal. The customer callback receives the reconciliation outcome. Regression and combined payment/Admin/Store suite passed 53/53 against an in-memory SQLite test database.


### Shared adapter and race acceptance — 2026-12-15

The provider contract/client now lives in `shared/payment_gateways/`; existing imports under `website.payment_gateways` stay compatible. `ZarinPalConfig` supports explicit configuration so another Django app can reuse the provider adapter without importing this site's Django settings. See `docs/integrations/zarinpal/README_FA.md` for exact requirements, environment sample, setup sequence, infrastructure and acceptance matrix.

The final payment settlement checks both Order and Payment terminal states. A verified late callback for a cancelled Payment is stored for Finance reconciliation without reactivation, ledger credit or a fresh charge; unknown outcomes likewise block another attempt. Pending attempt TTL uses last update so an actively verifying old attempt is not expired merely because it was created earlier.
