# contact page

from django.db import models

class ContactPage(models.Model):
    tagline = models.CharField(max_length=160, default='Your Perfect Stationery Partner Is Just a Message Away.')
    hero_image = models.ImageField(upload_to="contact/", blank=True, null=True)
    map_image  = models.ImageField(upload_to="contact/", blank=True, null=True)
    address = models.TextField(default="78 Beechwood Ave.\nSarasota, FL 34231")
    email = models.EmailField(default="example@gmail.com")
    phone_primary = models.CharField(max_length=20, default="019457896332")
    phone_secondary = models.CharField(max_length=20, blank=True, default="016457896333")

    def __str__(self):
        return "Contact Page"
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MaxValueValidator


# product shop page
class Product(models.Model):
    # Category now stored inside Product (choices from your shop)
    CATEGORY_CHOICES = [
        ("office", "Office Basics"),
        ("files",  "Files & Folders"),
        ("paper",  "Paper & Notebooks"),
        ("pens",   "Pens & Writing"),
        ("school", "School Supplies"),
    ]

    # (optional) owner
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name="created_products"
    )

    # Category + core fields (from ProductCategory + Product)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES)
    name = models.CharField(max_length=200, unique=True)          # e.g., Scientific Calculator
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    rating = models.FloatField(default=0.0,
                               validators=[MinValueValidator(0.0), MaxValueValidator(5.0)])  # 0–5
    price = models.DecimalField(max_digits=10, decimal_places=2)   # e.g., 50.00
    bulk_offer = models.CharField(max_length=255, blank=True, null=True)  # e.g., "Buy 10 @ Rs.249"
    slug = models.SlugField(unique=True, blank=True)

    # Detail content (from ProductDetail)
    functionality = models.TextField(help_text="~15 lines describing detailed functionality.")

    # Features (from ProductFeature) — store as JSON list of strings (5 bullets)
    features = models.JSONField(default=list, blank=True,
                                help_text="List of short feature strings (≈5 items).")

    # Reviews (from ProductReview) — store as JSON list of objects
    # each: {reviewer_name, rating(1–5), review_type('positive'|'neutral'|'critical'), review_text}
    reviews = models.JSONField(default=list, blank=True,
                               help_text="List of review objects with keys: reviewer_name, rating, review_type, review_text.")

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        indexes = [
            models.Index(fields=["slug"]),
            models.Index(fields=["name"]),
            models.Index(fields=["category"]),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        # keep UX constraints
        if isinstance(self.features, list) and len(self.features) > 5:
            self.features = self.features[:5]
        if isinstance(self.reviews, list) and len(self.reviews) > 5:
            self.reviews = self.reviews[:5]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    # Helpers for templates
    def feature_list(self):
        return self.features or []

    def review_list(self):
        return self.reviews or []
# about page
from django.db import models

class AboutPage(models.Model):
    # Hero + intro
    hero_image = models.ImageField(upload_to="about/", blank=True, null=True)
    tagline = models.CharField(max_length=120, default="Smart Supplies for Bright Futures.")
    intro_text = models.TextField(default=(
        "We provide quality stationery and school supplies to support learning, "
        "creativity, and organization. From classrooms to home desks, we're here to help "
        "students and educators stay prepared and inspired."
    ))

    # Three small feature images under intro
    feat_img_1 = models.ImageField(upload_to="about/", blank=True, null=True)
    feat_img_2 = models.ImageField(upload_to="about/", blank=True, null=True)
    feat_img_3 = models.ImageField(upload_to="about/", blank=True, null=True)

    # Pen & Pencil section
    pp_heading = models.CharField(max_length=40, default="PEN & PENCIL")
    pp_text = models.TextField(default=(
        "At Supplyhive, we believe a great pen is more than just a writing tool—it’s an "
        "expression of thought, precision, and personality. From smooth everyday ballpoints "
        "to elegant signature pens, we offer reliable writing instruments designed for comfort, style, and performance."
    ))
    pp_img_pen   = models.ImageField(upload_to="about/", blank=True, null=True)
    pp_img_pencil= models.ImageField(upload_to="about/", blank=True, null=True)

    # Bags section
    bags_heading = models.CharField(max_length=20, default="BAGS")
    bag_left_img  = models.ImageField(upload_to="about/", blank=True, null=True)
    bag_right_img = models.ImageField(upload_to="about/", blank=True, null=True)

    # All Stationery section
    all_heading = models.CharField(max_length=40, default="ALL STATIONERY")
    all_text    = models.TextField(default=(
        "We offer a wide range of stationery essentials, from notebooks, folders, and sticky notes "
        "to markers, staplers, and rulers. Each item is chosen for quality, functionality, and style—"
        "perfect for school, office, or creative use."
    ))
    all_left_img       = models.ImageField(upload_to="about/", blank=True, null=True)
    all_right_top_img  = models.ImageField(upload_to="about/", blank=True, null=True)
    all_right_bot_img  = models.ImageField(upload_to="about/", blank=True, null=True)

    def __str__(self):
        return "About Page"


class TeamMember(models.Model):
    name = models.CharField(max_length=60)
    role = models.CharField(max_length=60)
    photo = models.ImageField(upload_to="team/")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.name} – {self.role}"


# home page
from django.db import models

class HomePage(models.Model):
    # Hero section (3 images staggered)
    hero_img1 = models.ImageField(upload_to="home/", blank=True, null=True)
    hero_img2 = models.ImageField(upload_to="home/", blank=True, null=True)
    hero_img3 = models.ImageField(upload_to="home/", blank=True, null=True)

    # Tagline & subheading
    tagline = models.CharField(max_length=120, default="Essential Stationery, Exceptional Supply")
    subheading = models.TextField(default=(
        "From pens to paper, we deliver quality tools that power classrooms, offices, and creativity. "
        "Bulk pricing, reliable service, and everything your workspace needs—right at your fingertips."
    ))

    # Three feature images under tagline
    feat_img1 = models.ImageField(upload_to="home/", blank=True, null=True)
    feat_img2 = models.ImageField(upload_to="home/", blank=True, null=True)
    feat_img3 = models.ImageField(upload_to="home/", blank=True, null=True)

    # Right column image (notebook)
    right_image = models.ImageField(upload_to="home/", blank=True, null=True)

    # 1. Writing Essentials
    sec1_title = models.CharField(max_length=80, default="Writing Essentials")
    sec1_text = models.TextField(default=(
        "From everyday ballpoint pens to premium gel pens and highlighters, our writing tools ensure clarity, comfort, and reliability. "
        "Perfect for classrooms, offices, or creative spaces, these essentials are built to support productivity and expression at every level."
    ))

    # 2. Paper Products
    sec2_title = models.CharField(max_length=80, default="Paper Products")
    sec2_text = models.TextField(default=(
        "Whether it’s notebooks, notepads, printer paper, or sticky notes, our paper supplies cover every need. "
        "Designed for durability and smooth performance, these products are ideal for note-taking, organizing, printing, or planning in any setting."
    ))

    # 3. Classroom & Office Tools
    sec3_title = models.CharField(max_length=80, default="Classroom & Office Tools")
    sec3_text = models.TextField(default=(
        "Keep workspaces equipped and efficient with rulers, staplers, scissors, erasers, and more. "
        "These tools bring order and precision to daily tasks, making them indispensable in both educational and professional environments."
    ))

    def __str__(self):
        return "Home Page"


from decimal import Decimal
from django.conf import settings
from .models import Product

class Cart:
    def __init__(self, request):
        """
        Initialize the cart using session.
        """
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False):
        """
        Add a product or update its quantity.
        Stored in session as { "id": { "quantity": int, "price": str } }
        """
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                "quantity": 0,
                "price": str(product.price),  # store as string for JSON serializable
            }
        if override_quantity:
            self.cart[product_id]["quantity"] = quantity
        else:
            self.cart[product_id]["quantity"] += quantity
        self.save()

    def set_quantity(self, product, quantity):
        """
        Set an exact quantity for a product.
        """
        product_id = str(product.id)
        if product_id in self.cart:
            self.cart[product_id]["quantity"] = quantity
            if self.cart[product_id]["quantity"] <= 0:
                del self.cart[product_id]  # remove if 0
            self.save()

    def remove(self, product):
        """
        Remove a product completely.
        """
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """
        Iterate over items and attach Product objects temporarily.
        """
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)

        for product in products:
            # copy to avoid writing product object back to session
            item = self.cart[str(product.id)].copy()
            item["product"] = product
            item["total_price"] = Decimal(item["price"]) * item["quantity"]
            yield item

    def __len__(self):
        """
        Count items in cart.
        """
        return sum(item["quantity"] for item in self.cart.values())

    def get_total_price(self):
        """
        Total cart value.
        """
        return sum(Decimal(item["price"]) * item["quantity"] for item in self.cart.values())

    def save(self):
        """
        Save session.
        """
        self.session[settings.CART_SESSION_ID] = self.cart
        self.session.modified = True

    def clear(self):
        """
        Empty the cart completely.
        """
        if settings.CART_SESSION_ID in self.session:
            del self.session[settings.CART_SESSION_ID]
            self.session.modified = True
        self.cart = {}


from django.db import models

class TrendingItem(models.Model):
    image = models.ImageField(upload_to="trending/")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"Trending Item {self.order}"


class CustomerTestimonial(models.Model):
    heading = models.CharField(max_length=200, default="Customer Testimonial")
    tagline = models.TextField(blank=True, null=True)
    customer_image = models.ImageField(upload_to="testimonials/")
    review = models.TextField()
    customer_name = models.CharField(max_length=100)
    customer_role = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.customer_name
from django.db import models
from django.conf import settings
from . models import Product   # adjust if Product is in another app

class Order(models.Model):
    PAYMENT_CHOICES = [
        ("cod", "Cash on Delivery"),
        ("upi", "UPI"),
        ("debit", "Debit Card"),
        ("credit", "Credit Card"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    street_address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product.name} × {self.quantity}"



# category banner
# shop/models.py
from django.db import models

class CategoryBanner(models.Model):
    CATEGORY_CHOICES = [
        ("office", "Office Basics"),
        ("files",  "Files & Folders"),
        ("paper",  "Paper & Notebooks"),
        ("pens",   "Pens & Writing"),
        ("school", "School Supplies"),
    ]

    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, unique=True)
    banner = models.ImageField(upload_to="banners/")

    def __str__(self):
        return f"{self.get_category_display()} Banner"
