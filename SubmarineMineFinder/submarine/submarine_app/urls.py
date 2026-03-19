"""
URL configuration for submarine project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from django.urls import path
from .import views
urlpatterns = [
    path('', views.index, name='index'),
    path('home', views.home, name='home'),
    path('register', views.register, name='register'),
    path('registerhandler', views.registerhandler, name='registerhandler'),
    path('login', views.submarinelogin, name='submarinelogin'),
    path('userhome', views.userhome, name='userhome'),
    path('predictpage', views.predictpage, name='predictpage'),
    path('predicthandler', views.predicthandler, name='predicthandler'),
    path('result', views.result, name='result'),

]
