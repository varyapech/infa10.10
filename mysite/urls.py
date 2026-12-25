from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('places/', views.places, name='places'),
    path('contacts/', views.contacts, name='contacts'),
]