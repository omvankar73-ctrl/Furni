"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from myapp import views

urlpatterns = [
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('signup/', views.signup, name='signup'),
    path('services/', views.services, name='services'),
    path('shop/', views.shop, name='shop'),
    path('thankyou/', views.thankyou, name='thankyou'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('fpass/', views.fpass, name='fpass'),
    path('otp/', views.otp, name='otp'),
    path('newpass/', views.newpass, name='newpass'),
    path('uprofile/', views.uprofile, name='uprofile'),
    path('uppass/', views.uppass, name='uppass'),
    path('sindex/', views.sindex, name='sindex'),
    path('add/', views.add, name='add'),
    path('view/',views.view,name='view'),
    path('delete/<int:pk>/', views.delete, name='delete'),
    path('edit/<int:pk>/', views.edit, name='edit'),
    path('addwhis/<int:pk>/', views.addwhis, name='addwhis'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('deletewhis/<int:pk>/', views.deletewhis, name='deletewhis'),
    path('myorder/', views.myorder, name='myorder'),
    path('addcart/<int:pk>/', views.addcart, name='addcart'),
    path('deletecart/<int:pk>/', views.deletecart, name='deletecart'),
    path('updatecart/<int:pid>/', views.updatecart, name='updatecart'),
    path('removecart/<int:pid>/', views.removecart, name='removecart'),
    path('success/', views.success, name='success'),
]