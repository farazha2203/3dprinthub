from __future__ import annotations

from decimal import Decimal

from django import forms
from django.core.exceptions import ValidationError


class ZarinPalAdminSettingsForm(forms.Form):
    gateway_name = forms.CharField(label="نام درگاه", max_length=120)
    description = forms.CharField(label="توضیحات", max_length=255)
    minimum_toman = forms.IntegerField(label="حداقل مبلغ (تومان)", min_value=0)
    maximum_toman = forms.IntegerField(label="حداکثر مبلغ (تومان)", min_value=1, required=False)
    currency = forms.ChoiceField(
        label="واحد پول",
        choices=[("IRT", "تومان — IRT"), ("IRR", "ریال — IRR")],
    )
    fee_percent = forms.DecimalField(
        label="کارمزد درگاه (درصد)",
        min_value=Decimal("0"),
        max_value=Decimal("100"),
        max_digits=5,
        decimal_places=2,
        help_text="نرخ ثبت‌شده برای گزارش است و به مبلغ پرداخت مشتری افزوده نمی‌شود.",
    )
    enabled = forms.BooleanField(label="درگاه فعال باشد؟", required=False)
    sandbox = forms.BooleanField(label="حالت تست (Sandbox)", required=False, initial=True)
    is_default = forms.BooleanField(label="روش پیش‌فرض پرداخت آنلاین باشد؟", required=False)
    merchant_id = forms.CharField(
        label="شناسه پذیرنده زرین‌پال (Merchant ID)",
        required=False,
        max_length=64,
        strip=True,
        widget=forms.PasswordInput(
            render_value=False,
            attrs={"autocomplete": "new-password", "dir": "ltr", "placeholder": "برای ثبت یا جایگزینی وارد کنید"},
        ),
        help_text="برای نگه‌داشتن شناسه فعلی، این فیلد را خالی بگذارید. مقدار قبلی نمایش داده نمی‌شود.",
    )
    clear_merchant_id = forms.BooleanField(label="حذف شناسه پذیرنده ذخیره‌شده", required=False)
    confirm_live_mode = forms.BooleanField(
        label="فعال‌سازی حالت واقعی را تأیید می‌کنم",
        required=False,
        help_text="فقط مدیر ارشد؛ به‌معنی پذیرش تراکنش واقعی است.",
    )

    def __init__(self, *args, actor=None, existing_merchant=False, **kwargs):
        self.actor = actor
        self.existing_merchant = bool(existing_merchant)
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, (forms.TextInput, forms.PasswordInput, forms.NumberInput, forms.Select)):
                field.widget.attrs.setdefault("class", "vTextField")
                field.widget.attrs.setdefault("style", "width:100%;max-width:100%;box-sizing:border-box;padding:.6rem")
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault("style", "width:1.1rem;height:1.1rem;margin-top:.2rem")

    def clean_merchant_id(self):
        value = self.cleaned_data["merchant_id"].strip()
        if value and any(char.isspace() for char in value):
            raise ValidationError("شناسه پذیرنده نباید فاصله داشته باشد.")
        return value

    def clean(self):
        cleaned = super().clean()
        minimum = cleaned.get("minimum_toman")
        maximum = cleaned.get("maximum_toman")
        if minimum is not None and maximum is not None and maximum < minimum:
            self.add_error("maximum_toman", "حداکثر مبلغ باید برابر یا بیشتر از حداقل مبلغ باشد.")
        if cleaned.get("merchant_id") and cleaned.get("clear_merchant_id"):
            self.add_error("clear_merchant_id", "ثبت شناسه جدید و حذف شناسه قبلی را هم‌زمان انتخاب نکنید.")
        merchant_will_exist = bool(
            cleaned.get("merchant_id")
            or (self.existing_merchant and not cleaned.get("clear_merchant_id"))
        )
        if cleaned.get("enabled") and not merchant_will_exist:
            self.add_error("merchant_id", "برای فعال‌کردن درگاه ابتدا شناسه پذیرنده را ثبت کنید.")
        if cleaned.get("enabled") and not cleaned.get("sandbox"):
            if not getattr(self.actor, "is_superuser", False):
                self.add_error("confirm_live_mode", "حالت واقعی فقط توسط مدیر ارشد قابل تنظیم است.")
            if not cleaned.get("confirm_live_mode"):
                self.add_error("confirm_live_mode", "برای حالت واقعی، تأیید جداگانه را علامت بزنید.")
        return cleaned
