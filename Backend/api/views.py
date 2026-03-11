"""
API Views - Handle requests and return responses
"""

from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.utils import timezone
from datetime import timedelta, datetime
from django.db.models import Sum, Count, Avg
from django.contrib.auth.models import User
from .models import DashboardStats, ChartData, ActivityLog
from .Serializers import (
    DashboardStatsSerializer, 
    ChartDataSerializer, 
    ActivityLogSerializer,
    UserSerializer
)
import random
import string


class DashboardStatsViewSet(viewsets.ModelViewSet):
    """
    ViewSet for DashboardStats CRUD operations
    """
    queryset = DashboardStats.objects.all()
    serializer_class = DashboardStatsSerializer
    permission_classes = [AllowAny]  # Production la authentication use pannunga

    def get_queryset(self):
        """Custom queryset - return only latest stats"""
        return DashboardStats.objects.all().order_by('-updated_at')[:1]

class ChartDataViewSet(viewsets.ModelViewSet):
    """
    ViewSet for ChartData CRUD operations
    """
    queryset = ChartData.objects.all()
    serializer_class = ChartDataSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        """Filter by chart type, category, date range"""
        queryset = ChartData.objects.all()
        
        # Filter by chart type
        chart_type = self.request.query_params.get('chart_type', None)
        if chart_type:
            queryset = queryset.filter(chart_type=chart_type)
        
        # Filter by category
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category=category)
        
        # Filter by date range
        days = self.request.query_params.get('days', None)
        if days:
            try:
                days = int(days)
                cutoff_date = timezone.now().date() - timedelta(days=days)
                queryset = queryset.filter(date__gte=cutoff_date)
            except ValueError:
                pass
        
        return queryset.order_by('-date')

class ActivityLogViewSet(viewsets.ModelViewSet):
    """
    ViewSet for ActivityLog CRUD operations
    """
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        """Filter by user, action type, date range"""
        queryset = ActivityLog.objects.all()
        
        # Filter by user
        user_id = self.request.query_params.get('user', None)
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        
        # Filter by action type
        action_type = self.request.query_params.get('action_type', None)
        if action_type:
            queryset = queryset.filter(action_type=action_type)
        
        # Limit results
        limit = self.request.query_params.get('limit', 50)
        try:
            limit = int(limit)
            if limit > 0:
                queryset = queryset[:limit]
        except ValueError:
            pass
        
        return queryset


@api_view(['GET'])
def dashboard_summary(request):
    """
    Get comprehensive dashboard summary
    This is the main endpoint used by React frontend
    """
    # Get or create dashboard stats
    stats = DashboardStats.objects.first()
    if not stats:
        stats = DashboardStats.objects.create(
            total_users=1250,
            active_sessions=45,
            revenue_today=15250.50,
            new_signups=23
        )
    
    # Get recent activities (last 10)
    recent_activities = ActivityLog.objects.all()[:10]
    
    # Get chart data for last 30 days
    last_month = timezone.now().date() - timedelta(days=30)
    chart_data = ChartData.objects.filter(date__gte=last_month)
    
    # Get user count
    user_count = User.objects.count()
    
    # Update stats with actual user count
    stats.total_users = user_count
    stats.save()
    
    # Prepare response
    response_data = {
        'stats': DashboardStatsSerializer(stats).data,
        'recent_activities': ActivityLogSerializer(recent_activities, many=True).data,
        'chart_data': ChartDataSerializer(chart_data, many=True).data,
        'summary': {
            'total_chart_points': chart_data.count(),
            'total_activities': ActivityLog.objects.count(),
            'total_users': user_count,
        }
    }
    
    return Response(response_data)

@api_view(['POST'])
def generate_sample_data(request):
    """
    Generate sample data for testing
    Click the button in frontend to call this
    """
    try:
        # Clear existing data
        ChartData.objects.all().delete()
        ActivityLog.objects.all().delete()
        
        # Chart types and categories
        chart_types = ['line', 'bar', 'pie', 'area']
        categories = ['sales', 'users', 'revenue', 'traffic', 'engagement']
        
        # Generate 50 chart data points
        for i in range(50):
            # Random date within last 30 days
            random_days = random.randint(0, 30)
            random_date = timezone.now().date() - timedelta(days=random_days)
            
            ChartData.objects.create(
                chart_type=random.choice(chart_types),
                label=f"Data Point {i+1}",
                value=random.uniform(100, 1000),
                category=random.choice(categories),
                date=random_date,
                description=f"Sample data point {i+1}"
            )
        
        # Get some users for activities
        users = User.objects.all()
        
        # Activity actions
        actions = [
            ('login', 'User logged in'),
            ('login', 'User logged in from new device'),
            ('logout', 'User logged out'),
            ('view', 'Viewed dashboard'),
            ('view', 'Viewed reports'),
            ('download', 'Downloaded data report'),
            ('export', 'Exported chart data'),
            ('create', 'Created new report'),
            ('update', 'Updated profile settings'),
            ('delete', 'Deleted old data'),
        ]
        
        # Generate 100 activity logs
        for i in range(100):
            # Random timestamp within last 7 days
            random_hours = random.randint(0, 168)  # 7 days in hours
            random_time = timezone.now() - timedelta(hours=random_hours)
            
            action_type, action_desc = random.choice(actions)
            
            ActivityLog.objects.create(
                user=random.choice(users) if users and random.random() > 0.3 else None,
                action_type=action_type,
                action=action_desc,
                timestamp=random_time,
                ip_address=f"192.168.1.{random.randint(1, 255)}",
                user_agent="Mozilla/5.0 (Sample User Agent)",
                details={"sample": True, "iteration": i}
            )
        
        return Response({
            'message': 'Sample data generated successfully!',
            'stats': {
                'chart_points': 50,
                'activities': 100
            }
        }, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to generate sample data'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
def system_health(request):
    """
    Check system health status
    """
    try:
        # Check database connection
        db_status = 'ok'
        try:
            DashboardStats.objects.count()
        except:
            db_status = 'error'
        
        # Get system info
        response_data = {
            'status': 'healthy' if db_status == 'ok' else 'degraded',
            'timestamp': timezone.now(),
            'database': db_status,
            'stats': {
                'total_users': User.objects.count(),
                'total_chart_data': ChartData.objects.count(),
                'total_activities': ActivityLog.objects.count(),
            }
        }
        
        return Response(response_data)
        
    except Exception as e:
        return Response({
            'status': 'unhealthy',
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
def get_chart_summary(request):
    """
    Get chart data summary with aggregations
    """
    # Group by category
    category_summary = ChartData.objects.values('category').annotate(
        total_value=Sum('value'),
        average_value=Avg('value'),
        count=Count('id')
    )
    
    # Group by chart type
    type_summary = ChartData.objects.values('chart_type').annotate(
        total_value=Sum('value'),
        count=Count('id')
    )
    
    # Daily summary for last 7 days
    last_week = timezone.now().date() - timedelta(days=7)
    daily_summary = ChartData.objects.filter(date__gte=last_week).values('date').annotate(
        total_value=Sum('value'),
        count=Count('id')
    ).order_by('date')
    
    return Response({
        'by_category': category_summary,
        'by_chart_type': type_summary,
        'daily_summary': daily_summary,
        'total_points': ChartData.objects.count(),
        'total_value': ChartData.objects.aggregate(total=Sum('value'))['total'] or 0
    })