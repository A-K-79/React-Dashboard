"""
Django Admin Configuration
"""

from django.contrib import admin
from .models import DashboardStats, ChartData, ActivityLog

@admin.register(DashboardStats)
class DashboardStatsAdmin(admin.ModelAdmin):
    """Admin configuration for DashboardStats"""
    list_display = ['total_users', 'active_sessions', 'revenue_today', 'new_signups', 'updated_at']
    list_filter = ['updated_at']
    readonly_fields = ['updated_at']
    fieldsets = (
        ('Statistics', {
            'fields': ('total_users', 'active_sessions', 'revenue_today', 'new_signups')
        }),
        ('Metadata', {
            'fields': ('updated_at',)
        }),
    )

@admin.register(ChartData)
class ChartDataAdmin(admin.ModelAdmin):
    """Admin configuration for ChartData"""
    list_display = ['label', 'value', 'category', 'chart_type', 'date']
    list_filter = ['chart_type', 'category', 'date']
    search_fields = ['label', 'description']
    date_hierarchy = 'date'
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('label', 'value', 'category', 'chart_type')
        }),
        ('Additional Info', {
            'fields': ('description', 'date')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    """Admin configuration for ActivityLog"""
    list_display = ['user', 'action', 'action_type', 'timestamp', 'ip_address']
    list_filter = ['action_type', 'timestamp']
    search_fields = ['user__username', 'action', 'ip_address']
    date_hierarchy = 'timestamp'
    readonly_fields = ['timestamp']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'ip_address', 'user_agent')
        }),
        ('Activity Details', {
            'fields': ('action_type', 'action', 'details')
        }),
        ('Timestamp', {
            'fields': ('timestamp',)
        }),
    )