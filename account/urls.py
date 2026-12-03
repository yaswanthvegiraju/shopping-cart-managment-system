from django.urls import path
from . import views
urlpatterns=[
    path('login/',views.Login ,name = 'loginurl'),
    path('register/',views.register ,name = 'registerurl'),
    path('Logout/',views.Logout,name= 'logouturl'),
]
