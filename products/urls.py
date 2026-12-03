from django.urls import path
from . import views
urlpatterns=[
    path('home/',views.home ,name = 'homeurl'),
    path("detailpage/<int:pk>/",views.detailpage,name='detailurl'),
    path('product/',views.getproducts),
    
]