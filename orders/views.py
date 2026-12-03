from django.shortcuts import render,redirect
from django.views import View
from cart.models import Cart,CartItems
from .models import Orders,OrderItems


# Create your views here.

class CheckOut(View):
    def get(self, request):
        pass
    def post(self,request):
        user_obj = Cart.objects.get(user = request.user)
        cart_items = CartItems.objects.filter(cart_exact = user_obj)
        orderobj = Orders.objects.create(user = request.user)
        for i in cart_items:
            OrderItems.objects.create(order = orderobj,product = i.product,qty = i.qty,amount = i.qty*i.product.price)
            i.delete()
        user_obj.delete()
        return redirect('generatebillurl',orderobj = orderobj.ordno)
    



