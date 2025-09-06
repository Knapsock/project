from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list, name='order_list'),              # /orders/
    path('<int:pk>/', views.order_detail, name='order_detail'), # /orders/1/
    path('dashboard/', views.dashboard, name='dashboard'),      # /orders/dashboard/
]
