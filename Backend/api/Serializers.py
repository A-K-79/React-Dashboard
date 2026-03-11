"""
API Serializers - Convert model data to JSON
"""    

from rest_framework import serializers
from .models import DashboardStats, ChartData, ActivityLog
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    """
    User data serializer
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'date_joined']
        read_only_fields = ['id', 'date_joined']

class DashboardStatsSerializer(serializers.ModelSerializer):
    """
    Dashboard statistics serializer
    """
    class Meta:
        model = DashboardStats
        fields = '__all__'
        read_only_fields = ['updated_at']

class ChartDataSerializer(serializers.ModelSerializer):
    """
    Chart data serializer
    """
    chart_type_display = serializers.CharField(source='get_chart_type_display', read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    
    class Meta:
        model = ChartData
        fields = '__all__'
        read_only_fields = ['created_at']

class ActivityLogSerializer(serializers.ModelSerializer):
    """
    Activity log serializer with nested user data
    """
    username = serializers.CharField(source='user.username', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    action_type_display = serializers.CharField(source='get_action_type_display', read_only=True)

    ip_address=serializers.CharField(read_only=True)












































































































    
    
    class Meta:
        model = ActivityLog
        fields = [
            'id', 'user', 'username', 'user_email', 'action_type', 
            'action_type_display', 'action', 'timestamp', 'ip_address', 
            'user_agent', 'details'
        ]
        read_only_fields = ['timestamp']