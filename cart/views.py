from django.shortcuts import render,redirect
from django.http import HttpResponse
from products.models import products
from .models import Cart,CartItems
from django.contrib.auth.models import User
from django.db.models import Q,F

# Create your views here.
def addcart(request,pk):
    if request.method == 'POST':
        qty = int(request.POST.get('qty', 1))
        prd_object = products.objects.get(product_id=pk)
        cart_obj, created = Cart.objects.get_or_create(user=request.user)
        cart_item, item_created = CartItems.objects.get_or_create(Cart=cart_obj,products=prd_object,defaults={'quantity': qty})

        if not item_created:
            cart_item.quantity += qty
            cart_item.save()

        return redirect('homeurl')
    
def viewcart(request):
    if request.method == 'GET':
        cart_items = []
        cartobj=Cart.objects.filter(user=request.user)
         
        if len(cartobj)>0:
            cart_items=CartItems.objects.filter(cart= cartobj[0])
             
        return render(request,'cart/viewcart.html',{'data':cart_items}) 
def updatecart(request,pk):
    if request.method == 'POST':
        c_obj = Cart.objects.get(user = request.user)
        if 'remove' in request.POST:
            CartItems.objects.get(cartitemid = pk).delete()
        elif 'inc' in request.POST:
            CartItems.objects.filter(Q(cart = c_obj)& Q(cartitemid = pk)).update(qty = F('qty')+1)
        elif 'dec' in request.POST:
            CartItems.objects.filter(Q(cart = c_obj)&Q(cartitemid = pk)).update(qty = F('qty')-1)
        return redirect('viewcarturl')
    

         
         
        
     