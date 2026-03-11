"""
URL configuration for dashboard_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponseRedirect
from django.shortcuts import render

def home_view(request):
    """Simple home page with links"""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Dashboard API</title>
        <style>
            body { font-family: Arial; margin: 40px; line-height: 1.6; }
            h1 { color: #1976d2; }
            .endpoint { background: #f5f5f5; padding: 10px; margin: 10px 0; border-radius: 5px; }
            code { background: #e0e0e0; padding: 2px 5px; border-radius: 3px; }
            a { color: #1976d2; text-decoration: none; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1>🚀 Dashboard API Backend</h1>
        <p>Backend is running successfully! Use these endpoints:</p>

        <div class="endpoint">
            <strong>📊 <a href="/admin/">Admin Panel</a></strong><br>
            <code>/admin/</code> - Django admin interface
        </div>

        <div class="endpoint">
            <strong>🔌 <a href="/api/">API Root</a></strong><br>
            <code>/api/</code> - Main API endpoint
        </div>

        <div class="endpoint">
            <strong>📈 <a href="/api/dashboard-summary/">Dashboard Summary</a></strong><br>
            <code>/api/dashboard-summary/</code> - Complete dashboard data
        </div>

        <div class="endpoint">
            <strong>📊 <a href="/api/chart-data/">Chart Data</a></strong><br>
            <code>/api/chart-data/</code> - Chart Visualization data
        </div>

        <div class="endpoint">
            <strong>📋 <a href="/api/activities/">Activities</a></strong><br>
            <code>/api/activities/</code> - Recent activity logs
        </div>

        <div class="endpoint">
            <strong>❤️ <a href="/api/system-health/">System Health</a></strong><br>
            <code>/api/system-health/</code> - Health check endpoint
        </div>

        <hr>
        <p>
            <strong>Frontend:</strong> Make sure your React app is running on
            <a href="http://localhost:3000">http://localhost:3000</a>
        </p>
    </body>
    </html>
    """
    from django.http import HttpResponse
    return HttpResponse(html)


urlpatterns = [
    path("", home_view, name="home"),
    path("admin/", admin.site.urls),
    path('api/', include('api.urls')),
    
]

# Telling how to handle the media files 
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
