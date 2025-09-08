from .models import Cart

def cart_count(request):
    """
    Adds the total number of items in the cart to all templates.
    """
    cart = Cart(request)
    return {"cart_count": len(cart)}
