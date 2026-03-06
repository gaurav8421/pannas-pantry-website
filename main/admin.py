from django.contrib import admin
from .models import (
    BlogPost,
    EmailVerificationOTP,
    Order,
    OrderItem,
    Payment,
    Product,
    ProductImage,
    ProductReview,
)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "published_date", "is_published", "updated_at")
    list_filter = ("is_published", "published_date")
    search_fields = ("title", "summary", "content")
    prepopulated_fields = {"slug": ("title",)}


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ("image_url", "alt_text", "sort_order", "is_primary")


class ProductReviewInline(admin.TabularInline):
    model = ProductReview
    extra = 0
    fields = ("reviewer_name", "rating", "title", "is_approved", "created_at")
    readonly_fields = ("created_at",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "sku",
        "category",
        "price",
        "stock_status",
        "quantity",
        "is_low_stock",
        "is_published",
        "updated_at",
    )
    list_filter = (
        "category",
        "condition",
        "stock_status",
        "is_featured",
        "is_published",
        "return_eligible",
    )
    search_fields = ("name", "sku", "brand", "tags", "short_description")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at", "is_low_stock")
    inlines = [ProductImageInline, ProductReviewInline]
    fieldsets = (
        (
            "Basic Info",
            {
                "fields": (
                    "name",
                    "slug",
                    "sku",
                    "brand",
                    "category",
                    "condition",
                    "size",
                    "color",
                    "fabric",
                    "occasion",
                )
            },
        ),
        (
            "Descriptions",
            {
                "fields": (
                    "short_description",
                    "description",
                    "style_notes",
                    "care_instructions",
                )
            },
        ),
        (
            "Pricing",
            {
                "fields": (
                    "price",
                    "compare_at_price",
                    "cost_price",
                    "currency",
                )
            },
        ),
        (
            "Inventory & Shipping",
            {
                "fields": (
                    "quantity",
                    "low_stock_threshold",
                    "is_low_stock",
                    "stock_status",
                    "allow_backorder",
                    "return_eligible",
                    "shipping_days_min",
                    "shipping_days_max",
                    "weight_grams",
                    "country_of_origin",
                )
            },
        ),
        (
            "Visibility & SEO",
            {
                "fields": (
                    "is_featured",
                    "is_published",
                    "tags",
                    "seo_title",
                    "seo_description",
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )


@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ("product", "reviewer_name", "rating", "is_approved", "created_at")
    list_filter = ("is_approved", "rating", "created_at")
    search_fields = ("product__name", "reviewer_name", "title", "comment")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "product_name", "sku", "unit_price", "quantity", "line_total")
    can_delete = False


class PaymentInline(admin.StackedInline):
    model = Payment
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "order_number",
        "user",
        "first_name",
        "email",
        "total",
        "status",
        "payment_status",
        "created_at",
    )
    list_filter = ("status", "payment_status", "created_at")
    search_fields = ("order_number", "first_name", "last_name", "email", "phone")
    readonly_fields = ("order_number", "subtotal", "shipping_fee", "total", "created_at", "updated_at")
    inlines = [OrderItemInline, PaymentInline]


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("order", "payment_method", "payment_status", "amount", "transaction_id", "created_at")
    list_filter = ("payment_method", "payment_status", "created_at")
    search_fields = ("order__order_number", "transaction_id")


@admin.register(EmailVerificationOTP)
class EmailVerificationOTPAdmin(admin.ModelAdmin):
    list_display = ("user", "purpose", "code", "is_used", "expires_at", "created_at")
    list_filter = ("purpose", "is_used", "created_at")
    search_fields = ("user__username", "user__email", "code")
