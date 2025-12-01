from django.urls import path
from . import views

urlpatterns = [
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/add/', views.customer_create, name='customer_create'),
    path('customers/<slug:slug>/', views.customer_detail, name='customer_detail'),
    path('customers/<slug:slug>/edit/', views.customer_update, name='customer_update'),
    path('customers/<slug:slug>/delete/', views.customer_delete, name='customer_delete'),
]