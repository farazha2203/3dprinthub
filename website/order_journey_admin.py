from django import forms
from django.contrib import admin, messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import path, reverse
from django.utils.html import format_html
from django.utils.safestring import mark_safe

from .models import Order, OrderJourneyStep
from .order_journey import (
    advance_step, current_step, record_event, request_customer_action,
    seed_order_journey, skip_step,
)


class JourneyStepForm(forms.ModelForm):
    class Meta:
        model = OrderJourneyStep
        fields = ["number", "title", "public_description", "internal_note", "action_type", "requested_amount"]
        widgets = {
            "public_description": forms.Textarea(attrs={"rows": 3}),
            "internal_note": forms.Textarea(attrs={"rows": 2}),
        }

    def clean_number(self):
        number = self.cleaned_data["number"]
        order = self.instance.order
        if OrderJourneyStep.objects.filter(order=order, number=number).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("این شماره در همین سفارش استفاده شده است.")
        return number


def journey_admin_url(order):
    return reverse("admin:website_order_journey", args=[order.pk])


def install_order_journey_admin():
    model_admin = admin.site._registry.get(Order)
    if not model_admin or getattr(model_admin, "_journey_installed", False):
        return

    original_get_urls = model_admin.get_urls

    def get_urls():
        custom = [
            path("<int:order_id>/journey/", model_admin.admin_site.admin_view(model_admin.journey_view),
                 name="website_order_journey"),
        ]
        return custom + original_get_urls()

    def journey_view(request, order_id):
        order = get_object_or_404(Order.objects.select_related("customer"), pk=order_id)
        if not model_admin.has_view_or_change_permission(request, order):
            raise PermissionDenied
        seed_order_journey(order)
        steps = list(order.journey_steps.all())
        active = current_step(order)
        if request.method == "POST":
            step = get_object_or_404(OrderJourneyStep, pk=request.POST.get("step_id"), order=order)
            operation = request.POST.get("operation", "")
            try:
                if operation == "save":
                    form = JourneyStepForm(request.POST, instance=step)
                    if form.is_valid():
                        changed = form.save()
                        record_event(order, changed, request.user, "edited", changed.public_description,
                                     changed.internal_note, {"fields": list(form.changed_data)})
                        messages.success(request, "تغییرات مرحله ذخیره شد.")
                    else:
                        messages.error(request, "اطلاعات مرحله را بررسی کنید.")
                elif operation == "request":
                    request_customer_action(step, request.user)
                    messages.success(request, "درخواست برای مشتری نمایش داده شد.")
                elif operation == "advance":
                    advance_step(step, request.user)
                    messages.success(request, "مرحله تکمیل شد و مسیر ادامه یافت.")
                elif operation == "override":
                    reason = request.POST.get("reason", "").strip()
                    if not reason:
                        raise ValidationError("برای عبور اجباری دلیل لازم است.")
                    advance_step(step, request.user, override_reason=reason)
                    messages.success(request, "عبور با دلیل ثبت‌شده انجام شد.")
                elif operation == "skip":
                    skip_step(step, request.user, request.POST.get("reason", ""))
                    messages.success(request, "مرحله با ثبت دلیل رد شد.")
                else:
                    messages.error(request, "عملیات نامعتبر است.")
            except ValidationError as exc:
                messages.error(request, " ".join(exc.messages))
            return redirect("admin:website_order_journey", order_id=order.pk)

        for step in steps:
            step.journey_form = JourneyStepForm(instance=step)
        return render(request, "admin/website/order/journey.html", {
            **model_admin.admin_site.each_context(request),
            "title": f"مسیر تحویل سفارش #{order.pk}",
            "opts": Order._meta,
            "original": order,
            "order": order,
            "steps": steps,
            "active_step": active,
            "events": order.journey_events.select_related("actor", "step")[:80],
        })

    model_admin.get_urls = get_urls
    model_admin.journey_view = journey_view
    model_admin._journey_installed = True
    model_admin.readonly_fields = tuple(model_admin.readonly_fields) + ("journey_link", "journey_progress")
    def journey_link(obj):
        if not obj or not obj.pk:
            return "-"
        return format_html('<a class="button" href="{}">بازکردن ویزارد مسیر تحویل</a>', journey_admin_url(obj))
    journey_link.short_description = "مسیر مرحله‌ای تحویل"
    model_admin.journey_link = journey_link

    def journey_progress(obj):
        if not obj or not obj.pk:
            return "پس از ذخیره سفارش، مراحل نمایش داده می‌شوند."
        seed_order_journey(obj)
        status_styles = {
            "completed": ("تکمیل‌شده", "#15803d", "#dcfce7"),
            "skipped": ("ردشده", "#64748b", "#f1f5f9"),
            "in_progress": ("در حال انجام", "#1d4ed8", "#dbeafe"),
            "waiting_customer": ("منتظر مشتری", "#b45309", "#fef3c7"),
            "customer_replied": ("پاسخ مشتری؛ بررسی ادمین", "#7c3aed", "#ede9fe"),
            "pending": ("باقی‌مانده", "#475569", "#f1f5f9"),
        }
        cards = []
        for step in obj.journey_steps.all():
            label, color, background = status_styles.get(step.status, (step.get_status_display(), "#475569", "#f1f5f9"))
            cards.append(format_html(
                '<li style="display:flex;gap:12px;align-items:flex-start;min-width:210px;flex:1;padding:12px;border:1px solid #dbe3ee;border-radius:12px;background:#fff">'
                '<span style="display:grid;place-items:center;flex:0 0 30px;height:30px;border-radius:50%;background:{};color:{};font-weight:700">{}</span>'
                '<span><strong style="display:block;color:#172b4d">{}</strong><small style="display:inline-block;margin-top:6px;padding:3px 8px;border-radius:999px;background:{};color:{}">{}</small></span></li>',
                background, color, step.number, step.title, background, color, label,
            ))
        return format_html(
            '<section dir="rtl"><ol style="display:flex;flex-wrap:wrap;gap:10px;padding:0;margin:8px 0;list-style:none">{}</ol>'
            '<a class="button" href="{}">ویرایش و پیشبرد مراحل</a></section>',
            mark_safe("".join(str(card) for card in cards)), journey_admin_url(obj),
        )
    journey_progress.short_description = "مراحل سفارش: تکمیل‌شده، جاری و باقی‌مانده"
    model_admin.journey_progress = journey_progress
    model_admin.fieldsets = (("مسیر مرحله‌ای تحویل سفارش", {"fields": ("journey_progress",)}),) + tuple(model_admin.fieldsets)


install_order_journey_admin()
