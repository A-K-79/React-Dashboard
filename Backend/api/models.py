from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class DashboardStats(models.Model):
    """
    Main dashboard statistics model
    """
    total_users = models.IntegerField(default=0, help_text="Total registered users")
    active_sessions = models.IntegerField(default=0, help_text="Currently active users")
    revenue_today = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        default=0,
        help_text="Today's revenue"
    )
    new_signups = models.IntegerField(default=0, help_text="New signups today")
    updated_at = models.DateTimeField(auto_now=True, help_text="Last update time")

    class Meta:
        verbose_name = "Dashboard Statistic"
        verbose_name_plural = "Dashboard Statistics"

    def __str__(self):
        return f"Stats updated at {self.updated_at}"

class ChartData(models.Model):
    """
    Chart data model for visualizations
    """
    CHART_TYPES = [
        ('line', 'Line Chart'),
        ('bar', 'Bar Chart'),
        ('pie', 'Pie Chart'),
        ('area', 'Area Chart'),
    ]
    
    CATEGORIES = [
        ('sales', 'Sales'),
        ('users', 'Users'),
        ('revenue', 'Revenue'),
        ('traffic', 'Traffic'),
        ('engagement', 'Engagement'),
    ]
    
    chart_type = models.CharField(max_length=20, choices=CHART_TYPES, default='line')
    label = models.CharField(max_length=100, help_text="Data point label")
    value = models.FloatField(help_text="Numeric value")
    category = models.CharField(max_length=50, choices=CATEGORIES, default='sales')
    description = models.TextField(blank=True, null=True, help_text="Optional description")
    date = models.DateField(default=timezone.now, help_text="Date of data point")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Chart Data"
        verbose_name_plural = "Chart Data"
        ordering = ['-date']

    def __str__(self):
        return f"{self.get_chart_type_display()} - {self.label}: {self.value}"

class ActivityLog(models.Model):
    """
    User activity tracking model
    """
    ACTION_TYPES = [
        ('login', 'User Login'),
        ('logout', 'User Logout'),
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete'),
        ('view', 'View'),
        ('download', 'Download'),
        ('export', 'Export'),
    ]
    
    user = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        help_text="User who performed action"
    )
    action_type = models.CharField(max_length=20, choices=ACTION_TYPES, default='view')
    action = models.CharField(max_length=200, help_text="Action description")
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True, null=True, help_text="Browser info")
    details = models.JSONField(blank=True, null=True, help_text="Additional details")

    class Meta:
        verbose_name = "Activity Log"
        verbose_name_plural = "Activity Logs"
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['-timestamp']),
            models.Index(fields=['user', '-timestamp']),
        ]

    def __str__(self):
        user_name = self.user.username if self.user else 'Anonymous'
        return f"{user_name} - {self.action} at {self.timestamp}"