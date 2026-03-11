"""
Django Signals - Auto-update stats when events happen
"""

from django.db.models.signals import post_save, post_delete
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import DashboardStats, ActivityLog

@receiver(post_save, sender=User)
def user_created_handler(sender, instance, created, **kwargs):
    """Update user count when new user is created"""
    if created:
        stats = DashboardStats.objects.first()
        if stats:
            stats.total_users = User.objects.count()
            stats.new_signups += 1
            stats.save()
        
        # Log activity
        ActivityLog.objects.create(
            user=instance,
            action_type='create',
            action=f"New user registered: {instance.username}"
        )

@receiver(post_delete, sender=User)
def user_deleted_handler(sender, instance, **kwargs):
    """Update user count when user is deleted"""
    stats = DashboardStats.objects.first()
    if stats:
        stats.total_users = User.objects.count()
        stats.save()