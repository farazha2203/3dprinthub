# 3D PRINT HUB — دستور الزامی Master Worker
تاریخ: 2026-12-14 | وضعیت: PLANNED | هدف: بهبود مرحله‌ای محصول موجود، نه بازنویسی

## ۱. قبل از هر کار
AGENTS.md، CURRENT_STATE، ROADMAP، PATHS، ERRORS، HOST_CONSTRAINTS، active phase، shared/REGISTRY و کتابخانه‌های UI/UX و engineering را بخوان. سپس این سه سند را بر حسب کار بخوان:
- docs/library/3dprinthub/TOOLCHAIN_AND_REFERENCES_FA.md
- docs/library/3dprinthub/ADMIN_UI_ORDERS_REPORTS_FA.md
- docs/library/3dprinthub/ZARINPAL_INTEGRATION_FA.md
فیلدهای خالی/کهنه اسناد را با شواهد واقعی به‌روز کن؛ هیچ branch/path/نسخه/host یا قابلیت را حدس نزن. وضعیت local, remote, dirty worktree و production را جدا ثبت کن. WIP مالک حفظ شود. قبل از نصب، plugin/MCP list و نسخه dependency را بررسی کن. فایل‌های جدید فقط برای نیاز واقعی. منابع خارجی و لایسنس را رعایت کن.

## ۲. ابزار و گرافیک الزامی
- Context7 و official docs برای API و نسخه کتابخانه؛ Serena برای تحلیل سورس اگر موجود؛ GitHub برای تغییرات و تاریخچه.
- برای هر redesign معنی‌دار: Build Web Apps (frontend-app-builder/frontend-testing-debugging) و Figma در صورت دسترسی؛ ابتدا screenshot فعلی و طرح منسجم (ImageGen در صورت نیاز و موجود بودن)، سپس پیاده‌سازی مطابق طرح و Design System. جزئیات طرح گرافیکی و شواهد browser ثبت شوند. از طرح‌های تصادفی و template generic خودداری کن.
- برای هر گردش UI: Browser/Playwright، برای خطا/سرعت/network Chrome DevTools، برای داده مالی DBHub read-only فقط در صورت نیاز. اگر ابزار موجود نیست ذکر و روش معادل مجاز استفاده شود؛ ادعای استفاده ساختگی ممنوع. از کار با داده واقعی مشتری/merchant در ابزار خارجی خودداری کن.
- SmartBase Admin 2.3.1 و Tailwind 3.4.17 فعلی مبنا هستند؛ ابتدا امکانات داخلی SmartBase tables/charts/permissions/dashboard. تغییر stack، پنل موازی، Stripe/Supabase یا نصب React صرفاً به دلیل پیشنهاد پلاگین ممنوع. dependencyهای گرافیکی فقط برای gap اثبات‌شده.
- قبل از تغییر درگاه، مطالعه مستندات داخلی phase30 و official ZarinPal و SDK؛ حفظ adapter فعلی، ledger و flow manual. هیچ merchant secret یا پرداخت واقعی بدون مجوز.
- اطلاعات پذیرنده و تنظیمات کسب‌وکاری درگاه را فقط از فرم Admin همان سایت بگیر؛ مالک نباید Merchant ID، محیط، ارز یا محدودیت مبلغ را در source، `.env`، فایل پروژه، فرمان یا Git وارد کند. راز زیرساختی رمزنگاری برنامه جداست و فقط در secret store می‌ماند.

## ۳. ایجنت‌های تخصصی (مشاور محدود)
در Codex در صورت پشتیبانی از subagents، برای هر بسته بزرگ فقط ۲ تا ۳ کار مستقل را parallel واگذار کن؛ یک master مسئول تصمیم/تغییر کد. اسم‌ها نقش پیشنهادی‌اند، نه ایجنت نصب‌شده. اگر ابزار نیست، Master همان بررسی را انجام دهد.
| Role | ماموریت محدود | خروجی |
|---|---|---|
| hub_uiux_architect | inspect SmartBase، Figma/Design System، RTL، wizard، screenshots | گزارش طرح + ۳ تا ۵ تصمیم و مسیر فایل |
| hub_order_workflow_reviewer | مدل سفارش، quote و guards، مسیر admin/customer | state map و gapها با file/line |
| hub_financial_reports_reviewer | KPI، query، جمع مبالغ، هزینه/سود، ledger reconciliation | تعریف metrics و invariantها |
| hub_zarinpal_security_reviewer | بررسی request/verify، idempotency، callback، config، refund | ماتریس خطر/تست با شواهد |
| hub_3d_validation_advisor | فایل، mesh، estimation، preview، privacy | محدودیت‌ها و منابع رسمی |
| hub_acceptance_reviewer | اجرای تست محدود در local/staging، مرورگر، regression | pass/fail و screenshot، blockers |

ایجنت‌های مشاور read-only مگر task write جدا با scope و worktree مشخص؛ هیچ دو ایجنت هم‌زمان روی یک فایل مشترک کار نکنند. هیچ agent دسترسی production، اسرار، پرداخت واقعی یا عملیات چاپگر واقعی بدون مجوز نداشته باشد. خروجی کوتاه، evidence-based و bounded باشد. از multi-agent غیرضروری برای تغییر کوچک اجتناب کن.

## ۴. ترتیب اجرا
P0 DISCOVERY: inventory سورس و dependencies، صفحات و اسکرین‌شات، admin routes، جریان سفارش/quote/payment، تست‌های موجود، شاخه فعال؛ گزارش «موجود/ناقص/ناموجود/نامعلوم» و انتخاب یک gap با بیشترین ارزش. از main مستقیماً وضعیت production نتیجه نگیر.
P1 UI FOUNDATION: design tokens و کامپوننت مشترک، navigation، خوانایی/RTL/responsive، حالت‌ها؛ فقط اصلاح لازم.
P2 GUIDED ADMIN: setup checklist واقعی و ویزاردها، پیش‌نیازها و verification؛ تنظیمات حساس در gate مستقل.
P3 ORDER OPS: جداول، فیلترها، timeline، quote revision، workflow guard، پرتال مشتری و مدیریت فایل.
P4 REPORTS: KPI dictionary، queryها، داشبورد و گزارش drill-down واقعی و export در صورت نیاز؛ مالی با ledger تطبیق داده شود.
P5 PAYMENT: اگر شکاف واقعی در phase30 پیدا شد، رفع هدفمند، wizard و reconciliation؛ sandbox/mock، بدون فعال‌سازی واقعی.
P6 ACCEPTANCE: اجرای تست یکپارچه و browser، امنیت/RTL/performance، مستندات و مسیر release مطابق AGENTS.md.
این ترتیب پیشنهاد اجرایی است؛ عیب امنیتی یا مالی بحرانی در اولویت قرار گیرد. هر بار یک slice کوچک end-to-end با معیار پذیرش و پایان روشن. تصمیم‌های business نامعلوم مانند تعرفه، لغو، refund، مالیات و واحد پذیرنده را بدون تایید مالک فعال نکن. کار مستقل ادامه پیدا کند؛ blocker دقیق گزارش شود.

## ۵. معیار پایان
قابلیت هدف روی branch معتبر پیاده شده، داده و permission واقعی در local/staging آزمایش شده، تصاویر قبل/بعد مشاهده شده، unit/integration و build مربوط پاس یا blocker ثبت شده، ارقام گزارش با ledger سازگار و phase30 در محدوده مربوط پاس باشد. گزارشی که فقط screenshot زیبا دارد اما دکمه/داده کار نمی‌کند پذیرفته نیست. برای هر تغییر اسناد پروژه طبق AGENTS به‌روز شوند. از تکرار تست بدون تغییر فرضیه، افزودن ابزار بی‌دلیل، چرخه نامحدود، جعل نتیجه یا تغییرات مستقیم Production خودداری کن. عملیات release فقط از GitHub با commit تاییدشده و مجوز مطابق workflow موجود.

## ۶. گزارش پایان هر بسته
Task/scope، branch و SHA، docs/official references مورد استفاده، plugin/MCP واقعی و fallback، agent role/output، فایل‌های تغییرکرده، screenshot و مقایسه، تست/فرمان/نتیجه، ریسک و rollback، وضعیت phase و next exact task. وضعیت نامعلوم را NOT_VERIFIED ثبت کن. محدودیت‌های ابزار و کار انجام‌نشده پنهان نشوند.
