"""
API URL Configuration
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create a router for ViewSets
router = DefaultRouter()
router.register(r'stats', views.DashboardStatsViewSet, basename='stats')
router.register(r'chart-data', views.ChartDataViewSet, basename='chart-data')
router.register(r'activities', views.ActivityLogViewSet, basename='activities')

# Custom URL patterns
urlpatterns = [
    # Include router URLs
    path('', include(router.urls)),
    
    # Custom endpoints
    path('dashboard-summary/', views.dashboard_summary, name='dashboard-summary'),
    path('generate-sample-data/', views.generate_sample_data, name='generate-sample-data'),
    path('system-health/', views.system_health, name='system-health'),
    path('chart-summary/', views.get_chart_summary, name='chart-summary'),
]