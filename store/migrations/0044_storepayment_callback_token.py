import uuid

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("store", "0043_store_variant_rma_stock_refund_audit")]

    operations = [
        migrations.AddField(
            model_name="storepayment",
            name="callback_token",
            field=models.UUIDField(default=uuid.uuid4, db_index=True, editable=False, unique=True),
        ),
    ]
