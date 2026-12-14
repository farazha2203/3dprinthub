# 3D Print Hub — استاندارد طراحی، سفارش و گزارش
وضعیت: REQUIREMENTS / پیشنهادی برای پذیرش مرحله‌ای؛ هیچ قابلیت جدیدی صرفاً با ثبت این سند IMPLEMENTED نیست.

## ۱. مبنا و گرافیک
در ابتدا SmartBase bridge، templates/static، CSS موجود، صفحات عمومی و پنل مشتری را inventory و screenshot کن. design system موجود را حفظ و تکمیل کن؛ پالت/فونت/لوگو را از assets مجاز پروژه بخوان، فونت جدید بدون مجوز اضافه نکن. Figma و Build Web Apps/frontend-app-builder برای طرح‌های معنی‌دار به کار روند؛ در صورت دسترسی ImageGen برای concept و asset تصویری، نه تولید screenshot جعلی وضعیت. طرح و browser implementation را در viewport موبایل/تبلت/دسکتاپ مقایسه کن. در PR مسیر concept و screenshot واقعی، تفاوت‌ها و نتیجه بررسی را ثبت کن. نیازی به React migration نیست.

ظاهر مدرن صنعتی، دقیق، شیک و خوانا: sidebar منظم و جمع‌شونده، header جمع‌وجور، breadcrumb، جست‌وجو، action اصلی واضح، typography فارسی سلسله‌مراتبی، فضای سفید کنترل‌شده، آیکون یکدست، رنگ semantic برای وضعیت، جدول و نمودار با density مناسب. از gradient/animation/shadow تزیینی زیاد و کارت تو در تو خودداری کن. dark/light فقط اگر سازگار با طراحی موجود. در هر صفحه loading/empty/error/success/disabled/read-only و focus مشخص باشد. RTL واقعی با logical properties و LTR محدود برای کد رهگیری، اعداد، نام فایل و شماره‌ها؛ دسترسی با keyboard، label، contrast، reduced motion و WCAG 2.2 AA هدف بررسی است. هیچ ادعای دسترس‌پذیری کامل بدون تست.

## ۲. ویزاردهای پنل مدیریت
ویزارد setup وابستگی‌محور برای تنظیمات مهم:
1. اطلاعات کسب‌وکار، واحدها و حساب‌ها
2. تکنولوژی، پرینتر/ظرفیت در صورت پشتیبانی، مواد، رنگ، قیمت و خدمات تکمیلی
3. قوانین برآورد/پیش‌فاکتور و زمان تحویل
4. پرداخت (زرین‌پال و دستی)، شرایط لغو و بازگشت وجه
5. ارسال/تحویل و اطلاع‌رسانی
6. نقش‌ها، دسترسی، audit و امنیت
7. بررسی readiness و تست staging
ترتیب واقعی بعد از audit قابلیت‌های موجود تطبیق داده شود؛ پیش‌نیازهای مستقل را بی‌دلیل قفل نکن. هر گام «چیست، چرا، پیش‌نیاز، داده لازم، اثر، مقصد، اقدام بعدی، خطا، روش verify» را توضیح دهد. وضعیت Not configured / In progress / Configured / Verified / Blocked از داده واقعی، نه عدد ثابت. draft قابل ادامه در نشست بعدی، خلاصه قبل از تایید، برگشت امن، validation سمت سرور و عدم اجرای دوباره action. درگاه production با ویزارد خودکار روشن نشود. secrets هرگز در UI عمومی یا screenshot نیایند.

## ۳. جریان سفارش
ابتدا مدل‌ها و workflow واقعی را map کن. مدل پیشنهادی برای gap analysis:
درخواست/آپلود فایل -> اعتبارسنجی هندسه و اطلاعات -> انتخاب فناوری/ماده/رنگ/تعداد/کیفیت -> بررسی فنی و برآورد -> پیش‌فاکتور نسخه‌دار -> تایید مشتری -> بیعانه/پرداخت -> صف تولید -> چاپ -> کنترل کیفیت -> تکمیل/پرداخت مانده -> ارسال/تحویل -> بایگانی.
مسیرهای نیاز به اصلاح فایل، پیشنهاد قیمت مجدد، لغو، پرداخت ناموفق، چاپ ناموفق/reprint، توقف و refund جدا باشند. وضعیت سفارش، پیش‌فاکتور، پرداخت، تولید و ارسال را یک فیلد مبهم مشترک نکن. transitionها در backend با نقش و guard، timestamp، actor، علت و audit؛ فرم مرحله بعد فقط پیش‌نیاز معتبر را بپذیرد. نسخه پیش‌فاکتور تاییدشده immutable؛ تغییر قیمت نیاز به revision تاییدشده. حساب مالی مرکزی و phase30 موجود reuse شود.

ادمین: نمای table با search، وضعیت، فیلتر تاریخ/ماده/پرداخت/مسئول، saved filter، sort، pagination سروری، export مجاز، detail با timeline، فایل، quote، پرداخت و تولید. Kanban در صورت ارزش عملی، معادل accessible list و transition server-validated. اقدام گروهی فقط محدود به مجوز و تایید. جست‌وجوی مشتری و سفارش مطابق حریم خصوصی.
مشتری: wizard سفارش واضح، preview در صورت امکان، نمایش مرحله/اقدام بعدی/برآورد زمان (تخمین نه وعده)، پیش‌فاکتور و پرداخت، مانده، فایل‌های مجاز، تاریخچه، پیام‌ها و ارسال. مشتری فقط سفارش خود را می‌بیند. گالری، مدل و فایل خصوصی بدون رضایت منتشر نشود.

## ۴. قیمت‌گذاری چاپ
اول قوانین موجود را حفظ کن. گزینه‌های تنظیم‌پذیر در صورت نیاز تاییدشده: ماده و قیمت هر واحد، مصرف واقعی/تخمینی، زمان ماشین، نرخ ساعتی، setup، ضایعات/support، post-processing، بسته‌بندی، ارسال، تخفیف، مالیات در صورت شمول و هزینه خدمت. نرخ‌ها و واحدها و نسخه quote ثابت بمانند. حجم mesh نامعتبر یا باز نباید به قیمت قطعی تبدیل شود؛ unit در STL صریح، bounding box/مقیاس قابل اصلاح و نیاز به بررسی انسانی روشن. بدون slicing معتبر عدد زمان/مصرف را واقعی جا نزن. Decimal یا integer monetary unit، rounding یکپارچه، snapshot تنظیمات. اطلاعات مدل، مواد و ابعاد را با validation backend ثبت کن.

## ۵. داشبورد و گزارش حرفه‌ای
هر KPI باید تعریف، منبع (model/query)، timezone، بازه، واحد، وضعیت‌های شامل/مستثنی، null/zero handling و drill-down داشته باشد. داده demo به‌وضوح علامت‌دار و از production جدا. جدول داده در کنار نمودار یا جایگزین accessible؛ رنگ تنها نشانگر نباشد. SmartBase native chart/list/aggregate widgets اولویت دارد. chart engine دوم فقط بعد از اثبات gap.

| شاخص | نمایش پیشنهادی | تعریف اولیه (با مدل واقعی تطبیق) |
|---|---|---|
| سفارش جدید، باز، معوق، تحویل‌شده | KPI + trend/فیلتر | شمارش unique order بر اساس رخداد/وضعیت تعریف‌شده |
| فروش، وصول، مانده | line/bar + drill-down | فاکتور تایید، پرداخت verify/manual approved، outstanding جدا |
| درآمد خالص، هزینه مستقیم، سود | bar/waterfall | طبق مبنای تاییدشده؛ پرداخت با درآمد یکسان فرض نشود؛ missing cost = ناقص |
| پیش‌فاکتور -> سفارش | funnel/جدول | cohort و denominator ثابت، نه نسبت گمراه‌کننده |
| ظرفیت و صف | جدول workload + timeline | زمان برنامه‌ریزی‌شده و واقعی جدا؛ telemetry فقط اگر موجود |
| مصرف ماده و ضایعات | stacked bar | estimate و actual جدا؛ واحد g/kg دقیق |
| کیفیت و چاپ مجدد | trend + reasons | تعداد تلاش/سفارش و علت شکست، denominator مشخص |
| زمان تحویل | trend + جدول SLA | زمان ثبت تا تحویل، سفارش‌های باز جدا |
| پرداخت معلق و مغایرت | actionable table | verify unknown, duplicate detection, refunds و settlement pending |
| مشتری و خدمات | جدول و trend | repeat orders، سفارش به تفکیک ماده/خدمت، بدون exposure غیرضروری |

نمای تنظیم‌پذیر گزارش با بازه تاریخ، timezone، تاریخ شمسی در UI در صورت وجود، فیلتر نقش/وضعیت، ستون، grouping و export Excel/PDF فقط با نیاز. تاریخ ذخیره‌سازی و نمایش از هم جدا. کلیک روی KPI باید به ردیف‌های مبدأ همان فیلتر برسد. export permission، formula injection و pagination را بررسی کن. Queryها با ORM aggregation/select_related/prefetch_related/EXPLAIN در صورت نیاز، نه SQL غیرضروری؛ no N+1. audit اختلاف ارقام.

## ۶. امنیت فایل سه‌بعدی و سفارش
فرمت مجاز و size/triangle/time/memory limits از policy مصوب؛ بررسی extension+content، نام فایل ذخیره امن، private storage و access control مستقل، parser/slicer محدود، subprocess بدون shell و بدون ورودی به command نامطمئن. Archive traversal/zip bomb در 3MF/ZIP را بررسی کن. thumbnail و viewer با lazy-load، CSP و fallback. اصل فایل را بدون مجوز overwrite نکن. کنترل دسترسی object-level برای download/quote/payment/export. هیچ فایل واقعی مشتری به ابزار خارجی بدون مجوز منتقل نشود. کنترل چاپگر واقعی یا اجرای G-code در این مأموریت فقط با مجوز مستقل؛ تست با simulator/mock.

## ۷. معیار پذیرش
- Desktop/mobile screenshots واقعی، RTL و focus/keyboard و حالت‌های خطا/empty؛ بدون fake metrics.
- Admin: setup ناقص، ذخیره draft، resume، prerequisite، فیلتر سفارش و drill-down، permission و export.
- Customer: سفارش آزمایشی، فایل سالم/نامعتبر، quote revision، پرداخت sandbox/mock و timeline، دسترسی cross-account ممنوع.
- Finance: ارقام گزارش با دفتر موجود و تست duplicate/refund/unknown reconcile شوند.
- Performance: baseline قبل/بعد، تعداد query/زمان پاسخ و حجم bundle، regression مهم حل یا صریح BLOCKED.
- هیچ screenshot یا تست UI به‌تنهایی پذیرش financial/security نیست.
