from django.urls import path
from . import views

from . import payments, analytics, invoices

urlpatterns = [
    path('master/dashboard/', views.master_dashboard, name='master_dashboard'),
    path('copy/dashboard/', views.copy_dashboard, name='copy_dashboard'),
    path('stripe/webhook/', views.stripe_webhook, name='stripe_webhook'),
]
