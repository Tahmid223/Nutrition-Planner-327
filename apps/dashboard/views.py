from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.calculator.models import UserProfile, CalorieCalculation
from apps.progress.models import WeightEntry
from apps.content.models import NutritionTip
import random

@login_required
def dashboard_home(request):
    try:
        profile = request.user.profile
        calculation = request.user.calculations.first()
        recent_weights = WeightEntry.objects.filter(user=request.user).order_by('-log_date')[:5]
        
        # Get a random nutrition tip
        tips = NutritionTip.objects.filter(is_active=True)
        if profile.goal_type:
            tips = tips.filter(target_goal__in=[profile.goal_type, 'general'])
        
        tip_of_day = None
        if tips.exists():
            tip_of_day = tips.order_by('?').first()
        
        context = {
            'profile': profile,
            'calculation': calculation,
            'recent_weights': recent_weights,
            'tip_of_day': tip_of_day,
        }
        return render(request, 'dashboard/home.html', context)
    except UserProfile.DoesNotExist:
        messages.info(request, 'Please complete your profile setup first.')
        return redirect('calculator:step', step=1)

@login_required
def profile_view(request):
    try:
        profile = request.user.profile
        calculations = request.user.calculations.all()[:5]
        
        context = {
            'profile': profile,
            'calculations': calculations,
        }
        return render(request, 'dashboard/profile.html', context)
    except UserProfile.DoesNotExist:
        messages.info(request, 'Please complete your profile setup first.')
        return redirect('calculator:step', step=1)

@login_required
def edit_profile(request):
    try:
        profile = request.user.profile
        
        if request.method == 'POST':
            # Update user info
            request.user.first_name = request.POST.get('first_name', '').strip()
            request.user.last_name = request.POST.get('last_name', '').strip()
            request.user.save()
            
            # Update profile info
            try:
                profile.height_cm = float(request.POST.get('height_cm', 0))
                profile.current_weight_kg = float(request.POST.get('current_weight_kg', 0))
                profile.target_weight_kg = float(request.POST.get('target_weight_kg', 0))
                profile.activity_level = request.POST.get('activity_level', '')
                profile.goal_type = request.POST.get('goal_type', '')
                profile.save()
                
                messages.success(request, 'Profile updated successfully!')
                return redirect('dashboard:profile')
            except (ValueError, TypeError) as e:
                messages.error(request, 'Please enter valid numbers for height and weight.')
        
        context = {'profile': profile}
        return render(request, 'dashboard/edit_profile.html', context)
    except UserProfile.DoesNotExist:
        messages.info(request, 'Please complete your profile setup first.')
        return redirect('calculator:step', step=1)