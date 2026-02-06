from django.urls import path
from . import views

app_name = 'donations'

urlpatterns = [
    path('donate/', views.donate_trees, name='donate_trees'),
    path('payment/', views.payment_confirmation, name='payment_confirmation'),
    path('success/<int:pk>/', views.donation_success, name='donation_success'),
    path('certificate/<int:pk>/', views.download_certificate, name='download_certificate'),
    path('list/', views.donation_list, name='donation_list'),
]
