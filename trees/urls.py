from django.urls import path
from . import views

app_name = 'trees'

urlpatterns = [
    # Public views
    path('', views.public_view, name='public_view'),
    path('tree/<int:pk>/', views.tree_detail, name='tree_detail'),
    
    # Authenticated views
    path('dashboard/', views.dashboard, name='dashboard'),
    path('list/', views.tree_list, name='tree_list'),
    path('add/', views.add_tree, name='add_tree'),
    
    # Reports
    path('report/', views.location_report, name='location_report'),
    
    # Location views
    path('locations/', views.location_list, name='location_list'),
    path('location/<int:pk>/', views.location_detail, name='location_detail'),
    path('location/<int:pk>/print/', views.print_qr_code, name='print_qr_code'),
    path('location-dashboard/', views.location_dashboard, name='location_dashboard'),
]
