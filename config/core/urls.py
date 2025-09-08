from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("shop/", views.shop, name="shop"),
    path("shop/<str:category>/", views.shop, name="shop"),
    path("product/<slug:slug>/", views.product_detail, name="product_detail"),
    path("about/", views.about_view, name="about"),
    path("contact/", views.contact_view, name="contact"),

    # authentication
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
path("order/track/", views.order_tracking, name="order_tracking"),

    # orders
    path("orders/", views.my_orders, name="my_orders"),
  

    path("cart/", views.cart_detail, name="cart_detail"),
    path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),

    path("cart/update/<int:product_id>/<str:action>/", views.update_cart, name="update_cart"),
    path("cart/buy/<int:product_id>/", views.buy_now, name="buy_now"),   # 👈 new
    path("payment/", views.payment, name="payment"),

]
