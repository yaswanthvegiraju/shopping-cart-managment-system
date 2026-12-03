from django.urls import path
from . import views

urlpatterns = [
    path('checkout/',views.CheckOut.as_view() , name ='checkouturl')
]