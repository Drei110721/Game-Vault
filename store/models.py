from django.conf import settings
from django.db import models
from django.utils.text import slugify
import uuid


def generate_order_number():
    return uuid.uuid4().hex[:12].upper()


class Purchase(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        SIMULATED = "simulated", "Demo order complete (no charge)"
        PAID = "paid", "Paid"
        FAILED = "failed", "Failed"

    class PaymentMethod(models.TextChoices):
        CARD = "card", "Credit or debit card"
        VISA = "visa", "Visa"
        MASTERCARD = "mastercard", "Mastercard"
        GCASH = "gcash", "GCash"
        MAYA = "maya", "Maya"
        QRPH = "qrph", "QR Ph"
        PAYPAL = "paypal", "PayPal"
        OTHER = "other", "Other payment method"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="purchases")
    game = models.ForeignKey("games.Game", on_delete=models.PROTECT, related_name="purchases")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default="php")
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.PENDING)
    payment_method = models.CharField(max_length=16, choices=PaymentMethod.choices, blank=True)
    stripe_session_id = models.CharField(max_length=255, unique=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} - {self.game} ({self.status})"


class Product(models.Model):
    name = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    category = models.CharField(max_length=80, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    is_demo = models.BooleanField(default=False, help_text="Demonstration listing; this never creates a real payment.")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name) or "product"
            slug = base
            suffix = 2
            while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{suffix}"
                suffix += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Awaiting payment"
        SIMULATED = "simulated", "Demo order complete (no charge)"
        PAID = "paid", "Paid"
        PROCESSING = "processing", "Processing"
        SHIPPED = "shipped", "Shipped"
        CANCELLED = "cancelled", "Cancelled"

    class PaymentMethod(models.TextChoices):
        CARD = "card", "Credit or debit card"
        VISA = "visa", "Visa"
        MASTERCARD = "mastercard", "Mastercard"
        GCASH = "gcash", "GCash"
        MAYA = "maya", "Maya"
        QRPH = "qrph", "QR Ph"
        PAYPAL = "paypal", "PayPal"
        OTHER = "other", "Other payment method"

    number = models.CharField(max_length=16, unique=True, default=generate_order_number)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="store_orders")
    customer_name = models.CharField(max_length=160)
    email = models.EmailField()
    phone = models.CharField(max_length=40)
    address_line1 = models.CharField(max_length=220)
    address_line2 = models.CharField(max_length=220, blank=True)
    city = models.CharField(max_length=120)
    province = models.CharField(max_length=120)
    postal_code = models.CharField(max_length=20)
    delivery_note = models.CharField(max_length=300, blank=True)
    shipping_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    payment_method = models.CharField(max_length=16, choices=PaymentMethod.choices, blank=True)
    paymongo_session_id = models.CharField(max_length=100, blank=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.number} — {self.customer_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="order_items")
    product_name = models.CharField(max_length=180)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} × {self.product_name}"
