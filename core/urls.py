from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services_overview, name='services_overview'),
    path('services/<slug:slug>/', views.service_detail, name='service_detail'),
    path('training/', views.training, name='training'),
    path('fiber/', views.fiber, name='fiber'),
    path('contact/', views.contact, name='contact'),
]
