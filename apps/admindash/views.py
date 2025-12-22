from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.utils import timezone
from datetime import timedelta
from apps.accounts.models import CustomUser
from apps.calculator.models import CalorieCalculation, UserProfile
from apps.progress.models import WeightEntry
from apps.content.models import NutritionTip
from django.db.models import Count, Avg

@staff_member_required
def admin_dashboard(request):
    # Analytics
    total_users = CustomUser.objects.count()
    verified_users = CustomUser.objects.filter(is_email_verified=True).count()
    
    # Active users in last 7 days
    week_ago = timezone.now() - timedelta(days=7)
    active_users = CustomUser.objects.filter(last_login__gte=week_ago).count()
    
    # Total calculations
    total_calculations = CalorieCalculation.objects.count()
    
    # Goal distribution - Fixed query to exclude null/empty values
    goal_stats = UserProfile.objects.exclude(
        goal_type__isnull=True
    ).exclude(
        goal_type=''
    ).values('goal_type').annotate(count=Count('id')).order_by('-count')
    
    context = {
        'total_users': total_users,
        'verified_users': verified_users,
        'active_users': active_users,
        'total_calculations': total_calculations,
        'goal_stats': goal_stats,
    }
    return render(request, 'admindash/dashboard.html', context)

@staff_member_required
def users_management(request):
    users = CustomUser.objects.all().order_by('-date_joined')
    context = {'users': users}
    return render(request, 'admindash/users.html', context)

@staff_member_required
def analytics_view(request):
    # Weekly signups
    week_ago = timezone.now() - timedelta(days=7)
    weekly_signups = CustomUser.objects.filter(date_joined__gte=week_ago).count()
    
    # Monthly signups
    month_ago = timezone.now() - timedelta(days=30)
    monthly_signups = CustomUser.objects.filter(date_joined__gte=month_ago).count()
    
    # Average calculations per user - Fixed calculation with proper handling
    total_users = CustomUser.objects.count()
    total_calculations = CalorieCalculation.objects.count()
    
    if total_users > 0:
        avg_calculations = round(total_calculations / total_users, 2)
    else:
        avg_calculations = 0
    
    context = {
        'weekly_signups': weekly_signups,
        'monthly_signups': monthly_signups,
        'avg_calculations': avg_calculations,
    }
    return render(request, 'admindash/analytics.html', context)

@staff_member_required
def content_management(request):
    tips = NutritionTip.objects.all().order_by('-created_at')
    context = {'tips': tips}
    return render(request, 'admindash/content.html', context)