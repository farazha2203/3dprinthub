# 3D Print Hub — کتابخانه ابزارها و مستندات توسعه
تاریخ: 2026-12-14 | وضعیت: PROPOSED / NOT_INSTALLED_BY_THIS_CHANGE

## واقعیت مخزن در زمان تدوین
مبنای بررسی GitHub main در 834ba6caa777727926be9e6d13f9562ac75518fc است: Django 6.0.7، Tailwind 3.4.17، django-smartbase-admin 2.3.1، smartbase_admin_bridge، Pillow، Channels/Redis در requirements، درگاه زرین‌پال با requests و تست‌های فاز ۳۰. نصب واقعی و runtime/host باید جداگانه بررسی شوند. CURRENT_STATE، ROADMAP و PATHS در main دارای فیلدهای خالی هستند؛ هیچ محیط یا وضعیت اجرایی را از آنها حدس نزنید.

## ۱. هسته ابزارهای Codex
| ابزار | نوع | اولویت/وظیفه | مرجع نصب و استفاده |
|---|---|---|---|
| Build Web Apps (OpenAI) | Plugin | REQUIRED برای طراحی/modernization معنی‌دار؛ frontend-app-builder و frontend-testing-debugging؛ بدون اجبار React/Stripe/Supabase | https://github.com/openai/plugins/tree/main/plugins/build-web-apps |
| Figma | Plugin/MCP | REQUIRED در redesign گسترده در صورت دسترسی؛ Design System، screen، component، prototype؛ طرح مصوب را به Django/Tailwind منتقل کن | https://github.com/openai/plugins/tree/main/plugins/figma |
| Browser یا Playwright MCP | Plugin/MCP | REQUIRED برای پذیرش واقعی نقش‌ها و گردش‌های کار | https://github.com/microsoft/playwright-mcp |
| Chrome DevTools MCP | MCP | REQUIRED هنگام تحلیل رندر، شبکه، خطا، عملکرد؛ ابزار کمکی QA مرورگر | https://github.com/ChromeDevTools/chrome-devtools-mcp |
| Context7 | Plugin/MCP | REQUIRED برای API کتابخانه، مستندات نسخه‌محور؛ Django/SmartBase/Tailwind | https://github.com/upstash/context7 |
| GitHub | Plugin/connector | REQUIRED برای سورس، review و تاریخچه؛ قواعد مخزن برقرار | https://github.com/openai/plugins |
| Serena | MCP/Plugin بسته به نسخه | RECOMMENDED برای تحلیل معنایی سورس و referenceها | https://github.com/oraios/serena |
| DBHub | MCP/Plugin | CONDITIONAL برای بررسی دیتابیس و گزارش؛ فقط حساب read-only، staging/داده ناشناس | https://github.com/bytebase/dbhub |
| DeepWiki | MCP | OPTIONAL شناخت معماری مخازن عمومی مرجع | https://deepwiki.com/ |
| Superpowers | Skills/Plugin | CONDITIONAL debugging/TDD/verification هدفمند، نه چرخه نامحدود | https://github.com/obra/superpowers |
| Marketing Skills | Skills/Plugin | CONDITIONAL صفحات عمومی و SEO/schema | https://github.com/coreyhaines31/marketingskills |
| OpenAI Developers | Plugin | OPTIONAL فقط اگر قابلیت AI واقعی تصویب شده | https://developers.openai.com/learn/developers-codex-plugin |
| Sentry | Plugin/service | OPTIONAL فقط با نیاز و رضایت؛ redaction داده حساس | https://sentry.io/ |

REQUIRED یعنی استفاده در محدوده مربوطه و در صورت دسترسی واقعی. نبود ابزار را ثبت کن، از مستندات رسمی و ابزار معادل مجاز استفاده کن، نتیجه استفاده را جعل نکن. نصب سرویس پولی، حساب جدید، ارسال مدل خصوصی یا اطلاعات پرداخت به ابزار خارجی بدون مجوز ممنوع. ابزارهای نصب‌شده را قبل از تغییر فهرست کن و نسخه/منبع را ثبت کن.

### نصب پیشنهادی روی Codex
در Plugins خود Codex ابتدا Build Web Apps، Figma، GitHub و Context7 را پیدا کن. برای MCP، نسخه فعلی CLI و راهنمای رسمی را بررسی کن (codex mcp --help و codex mcp list). نمونه‌های ثبت MCP (به‌شرط نصب Node و تأیید مالک):
- codex mcp add playwright -- npx -y @playwright/mcp@latest
- codex mcp add chrome-devtools -- npx -y chrome-devtools-mcp@latest
اینها مثال upstream هستند، نه دستور اجرای خودکار؛ در محیط واقعی نسخه تأییدشده را pin کن. Serena/DBHub/Context7 از راهنمای مخزن رسمی خود نصب شوند؛ secrets در config محلی/secret manager، نه Git. نسخه‌های MCP و دسترسی را smoke-test کن. هیچ نصب خودکاری توسط این سند انجام نشده است.

## ۲. کتابخانه‌های UI و گزارش (وابستگی پروژه، نه پلاگین Codex)
| مرجع | کاربرد | قاعده |
|---|---|---|
| SmartBase Admin | پنل، منو، permission، داشبورد، فیلترهای ذخیره‌شده، جدول و export | FIRST: نسخه موجود و bridge را توسعه بده؛ admin دوم نساز |
| Tailwind 3.4 | tokenها، طراحی RTL و responsive | FIRST: نسخه فعلی حفظ شود |
| Flowbite Stepper/RTL | الگوی stepper، drawer، dialog و فرم | reference-first؛ اگر لازم شد فقط نسخه سازگار با Tailwind 3 را بررسی کن، نه latest بدون بررسی |
| Django Forms/Formtools | validation فرم و wizard ذخیره‌پذیر | reuse جریان فعلی؛ formtools فقط اگر سازگار و نیاز ثابت شد |
| HTMX | تعامل جزئی بدون SPA | فقط در صورت نیاز و بدون تداخل با JS موجود |
| SmartBase chart/table | نمودار و جدول | انتخاب اول؛ امکانات نسخه 2.3.1 و bundle را inspect کن |
| Chart.js یا Apache ECharts | نمودار سفارشی | فقط یک موتور در صورت شکاف اثبات‌شده؛ Chart.js ساده، ECharts برای نمودار پیچیده |
| Tabulator | جدول بزرگ، pagination/filter server-side | بررسی موتور موجود SmartBase پیش از افزودن |
| Lucide | icon system | فقط اگر مجموعه موجود ناکافی است |
| axe-core / Lighthouse CI | accessibility و regression | ابزار QA، نه جایگزین تست واقعی |
| openpyxl | Excel | در صورت عدم کفایت export فعلی |
| pytest/Django test / Hypothesis | تست رفتار و invariants | اول runner فعلی |
| OWASP ASVS | امنیت | اجباری در auth/upload/payment |

مستندات رسمی و لینک‌های مرجع:
- SmartBase repository: https://github.com/SmartBase-SK/django-smartbase-admin
- SmartBase docs: https://smartbase-sk.github.io/django-smartbase-admin-docs/
- Dashboard: https://smartbase-sk.github.io/django-smartbase-admin-docs/docs/dashboard/
- Table: https://smartbase-sk.github.io/django-smartbase-admin-docs/docs/table/getting_started/
- Django: https://docs.djangoproject.com/en/6.0/
- Tailwind v3: https://v3.tailwindcss.com/docs
- Flowbite Stepper: https://flowbite.com/docs/components/stepper/
- Flowbite RTL: https://flowbite.com/docs/customize/rtl/
- Django Formtools: https://django-formtools.readthedocs.io/
- HTMX: https://htmx.org/docs/
- Chart.js: https://www.chartjs.org/docs/latest/
- ECharts: https://echarts.apache.org/handbook/en/
- ECharts accessibility: https://echarts.apache.org/handbook/en/best-practices/aria/
- Tabulator: https://www.tabulator.info/docs/
- Lucide: https://lucide.dev/
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- WAI ARIA patterns: https://www.w3.org/WAI/ARIA/apg/
- axe-core: https://github.com/dequelabs/axe-core
- Lighthouse CI: https://github.com/GoogleChrome/lighthouse-ci
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP cheat sheets: https://cheatsheetseries.owasp.org/
- Google Search Central: https://developers.google.com/search/docs
- Schema.org: https://schema.org/
- Codex subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents

## ۳. دانشنامه تخصصی چاپ سه‌بعدی
| مرجع | کاربرد محدود |
|---|---|
| https://trimesh.org/ | اندازه‌گیری mesh، bounding box، حجم در شرایط معتبر، تشخیص مسائل هندسی؛ نه اثبات قطعی printability |
| https://threejs.org/docs/ | preview STL/OBJ/3MF برحسب loader واقعی و محدودیت مرورگر؛ lazy-load و fallback |
| https://github.com/prusa3d/PrusaSlicer | مرجع slicing و estimate زمان/مصرف؛ نه نصب خودکار |
| https://docs.octoprint.org/en/main/api/ | مدل file/job/printer/status و API؛ فقط اگر اتصال چاپگر لازم و مجاز باشد |
| https://github.com/Arksine/moonraker | مرجع API اکوسیستم Klipper؛ مشروط به سخت‌افزار واقعی |
| https://3mf.io/spec/ | مشخصات فرمت 3MF |
| https://www.hubs.com/ و https://www.xometry.com/ | الگوی عمومی quote، انتخاب ماده، سفارش و وضعیت ساخت؛ بدون کپی طراحی یا داده خصوصی |

## ۴. سیاست اتخاذ ابزار
منابع جاری رسمی و نسخه نصب‌شده مقدم بر مثال‌ها هستند. درباره هر dependency جدید دلیل، نسخه، لایسنس، اندازه bundle، سازگاری و تست ثبت شود. از نصب موازی Unfold/AdminLTE/SmartBase و تغییر stack بدون تصمیم مستقل خودداری شود. از قبل کتابخانه docs/library/ui-ux و engineering و shared/REGISTRY.md را بخوان. مستندات خارجی فقط به‌صورت لینک و دانش مشتق‌شده ذخیره شوند، نه کپی کامل کتاب یا مستندات دارای کپی‌رایت.
