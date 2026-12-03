from django.urls import path
from . import views

urlpatterns =[
    path('addcart/<int:pk>/',views.addcart, name= 'addcarturl'),
    path('viewcart/',views.viewcart,name = 'viewcarturl'),
    path ('updatecart/<int:pk>/',views.updatecart, name = 'updatecarturl'),
    

    
]

