from django.shortcuts import render, redirect
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from django.shortcuts import render
from .models import HomePage
from .models import TrendingItem, CustomerTestimonial
import random
def home(request):
    page = HomePage.objects.first()
    trending_items = TrendingItem.objects.all()[:6]  # limit to 6
    testimonial = CustomerTestimonial.objects.first()
    all_products = list(Product.objects.all())
    featured = random.sample(all_products, min(3, len(all_products)))
    pens_paper = list(Product.objects.filter(category__in=["pens", "paper"]))
    pens_paper_featured = random.sample(pens_paper, min(3, len(pens_paper)))

    return render(request, "core/home.html", {"page": page,"trending_items": trending_items,
        "testimonial": testimonial,"featured": featured ,"pens_paper_featured": pens_paper_featured,})

def shop(request): return render(request, "core/shop.html")
def about_view(request): return render(request, "core/about.html")
def contact_view(request): return render(request, "core/contact.html")
def login_view(request): return render(request, "core/login.html")
def register_view(request): return render(request, "core/register.html")
def logout_view(request):
    auth_logout(request)
    return redirect("home")

    # my orders view
from django.contrib.auth.decorators import login_required
from .models import Order

from .models import OrderItem

@login_required
def my_orders(request):
    # join OrderItem → Order → Product
    items = OrderItem.objects.all().select_related("order", "product").filter(order__user=request.user).order_by("-order__created_at")
    order_items = (
        OrderItem.objects
        .select_related("order", "product")   # JOIN with order & product
        .filter(order__user=request.user)     # filter by logged-in user
        .order_by("-order__created_at")
    )
    return render(request, "core/orders.html", {"items": items})


from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import OrderItem, Order

@login_required
def order_tracking(request):
    # get the latest order for the user
    order = (
        Order.objects.filter(user=request.user)
        .order_by("-created_at")
        .first()
    )

    items = []
    if order:
        # get all items for that order
        items = (
            OrderItem.objects
            .select_related("order", "product")
            .filter(order=order)
        )

    return render(request, "core/order_tracking.html", {"items": items, "order": order})


from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, get_object_or_404, render
from .models import Product,Cart
from django.urls import reverse

def cart_count(request):
    """
    Adds the total number of items in the cart to all templates.
    """
    cart = Cart(request)
    return {"cart_count": len(cart)}
@login_required(login_url="login")
def add_to_cart(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product, quantity=1)
        # Redirect back to where the user came from
    return redirect(request.META.get("HTTP_REFERER", reverse("cart_detail")))
@login_required(login_url="login")
def remove_from_cart(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect("cart_detail")

@login_required(login_url="login")
def update_cart(request, product_id, action):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    item = next((i for i in cart if i["product"].id == product.id), None)

    if not item:
        return redirect("cart_detail")

    qty = item["quantity"]

    if action == "inc":
        cart.set_quantity(product, qty + 1)
    elif action == "dec":
        cart.set_quantity(product, qty - 1)

    return redirect("cart_detail")

@login_required(login_url="login")
def cart_detail(request):
    cart = Cart(request)
    return render(request, "core/cart.html", {"cart": cart})

from django.shortcuts import redirect, get_object_or_404
from .models import Product
from .models import Cart

@login_required(login_url="login")
def buy_now(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)

    # clear old cart completely
    cart.clear()

    # reinitialize a fresh cart & add only this product
    cart = Cart(request)
    cart.add(product=product, quantity=1, override_quantity=True)

    return redirect("cart_detail")   # or checkout page


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username","").strip()
        email    = request.POST.get("email","").strip()
        password = request.POST.get("password","").strip()

        if not username or not password:
            messages.warning(request, "Username and password are required.")
            return redirect("register")

        if User.objects.filter(username__iexact=username).exists():
            messages.info(request, "Already registered. Please login.")
            return redirect("login")

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully. Please login.")
        return redirect("login")

    return render(request, "core/register.html")


# def login_view(request):
#     if request.method == "POST":
#         username = request.POST.get("username", "").strip()
#         password = request.POST.get("password", "").strip()

#         # Username not found?
#         if not User.objects.filter(username__iexact=username).exists():
#             messages.error(request, "No username found. Register first.")
#             return redirect("register")

#         user = authenticate(request, username=username, password=password)
#         if user is None:
#             messages.error(request, "Invalid credentials.")
#             return redirect("login")

#         auth_login(request, user)
#         messages.success(request, f"Welcome, {user.username}!")
#         return redirect("home")     # <-- on success go to home

#     return render(request, "core/login.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        if not User.objects.filter(username__iexact=username).exists():
            messages.error(request, "No username found. Register first.")
            return redirect("register")

        user = authenticate(request, username=username, password=password)
        if user is None:
            messages.error(request, "Invalid credentials.")
            return redirect("login")

        auth_login(request, user)
        messages.success(request, f"Welcome, {user.username}!")

        # Redirect back to original page if ?next is present
        next_url = request.GET.get("next", "home")
        return redirect(next_url)

    else:
        # If someone was redirected to login
        if "next" in request.GET:
            messages.info(request, "Please login to continue")

    return render(request, "core/login.html")


def logout_view(request):
    auth_logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("home")


# contact page view
import re
from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactPage

NAME_RE   = re.compile(r"^[A-Za-z ]+$")
PHONE_RE  = re.compile(r"^[0-9]{10}$")
EMAIL_RE  = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def contact_view(request):
    page = ContactPage.objects.first()

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        message = request.POST.get("message", "").strip()

        # server-side validation
        if not NAME_RE.match(name):
            messages.error(request, "Name must contain letters and spaces only.")
            return redirect("contact")
        if not EMAIL_RE.match(email):
            messages.error(request, "Enter a valid email address.")
            return redirect("contact")
        if not PHONE_RE.match(phone):
            messages.error(request, "Phone number must be exactly 10 digits.")
            return redirect("contact")
        if not message:
            messages.error(request, "Message cannot be empty.")
            return redirect("contact")

        subject = f"New contact message from {name}"
        body = f"Name: {name}\nEmail: {email}\nPhone: {phone}\n\nMessage:\n{message}"
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [settings.CONTACT_RECEIVER_EMAIL])

        messages.success(request, "Message sent! We'll get back to you shortly.")
        return redirect("contact")

    return render(request, "core/contact.html", {"page": page})


# about page
from django.shortcuts import render
from .models import AboutPage, TeamMember

def about_view(request):
    page = AboutPage.objects.first()
    members = TeamMember.objects.all()[:3]  # show three like the mock
    return render(request, "core/about.html", {"page": page, "members": members})


# shop page
from django.shortcuts import render, get_object_or_404
from .models import Product,CategoryBanner

def shop(request, category=None):
    products = Product.objects.all()
    banner = CategoryBanner.objects.filter(category=category).first()

    # filter by category
    if category:
        products = products.filter(category=category)

    # filter by price
    price = request.GET.get("price")
    if price:
        min_price, max_price = map(int, price.split("-"))
        products = products.filter(price__gte=min_price, price__lte=max_price)

    return render(request, "core/shop.html", {
        "products": products,
        "category": category,
        "count": products.count(),
        "banner": banner,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, "core/product_detail.html", {"product": product})
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Cart, Order, OrderItem
from core.models import Product   # adjust if Product is in another app

def payment(request):
    cart = Cart(request)

    if request.method == "POST":
        try:
            name = request.POST.get("name")
            address = request.POST.get("address")
            city = request.POST.get("city")
            postal = request.POST.get("postal")
            payment_method = request.POST.get("payment")

            # Validation
            if not (name and address and city and postal and payment_method):
                return JsonResponse({"status": "error", "message": "Please enter all details"}, status=400)

            if len(cart) == 0:
                return JsonResponse({"status": "error", "message": "Cart is empty"}, status=400)

            # Save order
            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                name=name,
                street_address=address,
                city=city,
                postal_code=postal,
                payment_method=payment_method,
                total_price=cart.get_total_price() or 0,
            )

            # Save order items
            for item in cart:
                OrderItem.objects.create(
                order=order,
                product=item["product"],
                quantity=item["quantity"],
                price=item["total_price"],
            )

            # Clear cart
            cart.clear()

            return JsonResponse({
                "status": "success",
                "message": f"Order #{order.id} placed successfully!"
            })

        except Exception as e:
            # Debugging: return error in response
            return JsonResponse({"status": "error", "message": str(e)}, status=500)

    return render(request, "core/payment.html", {"cart": cart})
