from django.contrib import admin
from .models import ContactPage

@admin.register(ContactPage)
class ContactPageAdmin(admin.ModelAdmin):
    list_display = ("tagline", "email", "phone_primary")
    fieldsets = (
        ("Hero & Tagline", {"fields": ("tagline", "hero_image")}),
        ("Contact Cards", {"fields": ("address", "email", "phone_primary", "phone_secondary")}),
        ("Map", {"fields": ("map_image",)}),
    )
    # optional: allow only one ContactPage entry
    def has_add_permission(self, request):
        if ContactPage.objects.exists():
            return False
        return super().has_add_permission(request)
from django.contrib import admin
from django.utils.html import format_html
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "price", "rating", "created_by", "thumb")
    list_filter  = ("category", "rating", "created_by")
    search_fields = ("name", "slug", "bulk_offer", "functionality")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Primary", {
            "fields": ("created_by", "category", "name", "slug", "image")
        }),
        ("Commerce", {
            "fields": ("price", "bulk_offer", "rating")
        }),
        ("Functionality", {
            "fields": ("functionality",)
        }),
        ("Key Features (JSON list of strings)", {
            "fields": ("features",)
        }),
        ("Reviews (JSON list of objects)", {
            "fields": ("reviews",)
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at")
        }),
    )

    def thumb(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:40px;border-radius:4px;" />', obj.image.url)
        return "-"
    thumb.short_description = "Image"


# about page
# core/admin.py
from django.contrib import admin
from .models import AboutPage, TeamMember

@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Hero & Intro", {"fields": ("hero_image", "tagline", "intro_text")}),
        ("Feature Row (3 images)", {"fields": ("feat_img_1", "feat_img_2", "feat_img_3")}),
        ("Pen & Pencil", {"fields": ("pp_heading", "pp_text", "pp_img_pen", "pp_img_pencil")}),
        ("Bags", {"fields": ("bags_heading", "bag_left_img", "bag_right_img")}),
        ("All Stationery", {"fields": ("all_heading", "all_text", "all_left_img", "all_right_top_img", "all_right_bot_img")}),
    )
    list_display = ("tagline",)

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "order")      # name is first (link)
    list_display_links = ("name",)                # explicit link field
    list_editable = ("order",)                    # now editable is not the link

# home page
from django.contrib import admin
from .models import HomePage

@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Hero Section", {"fields": ("hero_img1", "hero_img2", "hero_img3")}),
        ("Intro Text", {"fields": ("tagline", "subheading")}),
        ("Feature Row (3 images)", {"fields": ("feat_img1", "feat_img2", "feat_img3")}),
        ("Right Column Image", {"fields": ("right_image",)}),
        ("Section 1", {"fields": ("sec1_title", "sec1_text")}),
        ("Section 2", {"fields": ("sec2_title", "sec2_text")}),
        ("Section 3", {"fields": ("sec3_title", "sec3_text")}),
    )
    list_display = ("tagline",)
from django.contrib import admin
from .models import TrendingItem, CustomerTestimonial


@admin.register(TrendingItem)
class TrendingItemAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "image")
    list_editable = ("order",)


@admin.register(CustomerTestimonial)
class CustomerTestimonialAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "customer_role")


# category_banner
from django.contrib import admin
from .models import Product, CategoryBanner

@admin.register(CategoryBanner)
class CategoryBannerAdmin(admin.ModelAdmin):
    list_display = ("category", "banner")
