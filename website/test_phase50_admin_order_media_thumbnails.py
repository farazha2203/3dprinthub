from types import SimpleNamespace
from uuid import uuid4

from django.contrib import admin
from django.test import SimpleTestCase

from .admin import OrderAdmin, OrderAttachmentInline, OrderImageInline, Phase10OrderReferencePhotoInline
from .models import Order, OrderAttachment


class OrderAdminMediaThumbnailTests(SimpleTestCase):
    def test_summary_gallery_bounds_uploaded_reference_photos_and_keeps_full_image_link(self):
        reference = SimpleNamespace(
            image=SimpleNamespace(url="/media/orders/reference/front.jpg"),
            get_view_type_display=lambda: "نمای روبه‌رو",
        )
        order = SimpleNamespace(
            pk=1,
            images=SimpleNamespace(all=lambda: []),
            reference_photos=SimpleNamespace(all=lambda: [reference]),
            attachments=SimpleNamespace(all=lambda: []),
        )

        rendered = str(OrderAdmin.media_gallery(admin.site._registry[Order], order))

        self.assertIn('href="/media/orders/reference/front.jpg"', rendered)
        self.assertIn('src="/media/orders/reference/front.jpg"', rendered)
        self.assertIn("object-fit:contain", rendered)
        self.assertIn("height:120px", rendered)
        self.assertIn("max-width:100%", rendered)
        self.assertIn("max-height:480px", rendered)
        self.assertIn("overflow-y:auto", rendered)

    def test_order_image_inline_preview_uses_bounded_contain_thumbnail(self):
        obj = SimpleNamespace(image=SimpleNamespace(url="/media/orders/image.jpg"))

        rendered = str(OrderImageInline(Order, admin.site).image_preview(obj))

        self.assertIn('href="/media/orders/image.jpg"', rendered)
        self.assertIn("object-fit:contain", rendered)
        self.assertIn("height:120px", rendered)

    def test_reference_photo_inline_preview_uses_bounded_contain_thumbnail(self):
        obj = SimpleNamespace(
            image=SimpleNamespace(url="/media/orders/reference/top.jpg"),
            get_view_type_display=lambda: "نمای بالا",
        )

        rendered = str(
            Phase10OrderReferencePhotoInline(Order, admin.site).preview(obj)
        )

        self.assertIn('href="/media/orders/reference/top.jpg"', rendered)
        self.assertIn("object-fit:contain", rendered)
        self.assertIn("height:120px", rendered)

    def test_private_attachment_inline_preview_uses_secure_route_and_bounded_thumbnail(self):
        obj = SimpleNamespace(
            pk=1,
            public_token=uuid4(),
            original_name="reference.png",
            size_label="12 KB",
            is_image=True,
            is_pdf=False,
        )

        rendered = str(
            OrderAttachmentInline.file_summary(admin.site._registry[OrderAttachment], obj)
        )

        self.assertIn("/secure-order-files/", rendered)
        self.assertIn("object-fit:contain", rendered)
        self.assertIn("height:120px", rendered)
