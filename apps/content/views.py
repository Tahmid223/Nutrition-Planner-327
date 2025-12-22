from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import NutritionTip

@login_required
def tips_view(request):
    # Get user's goal if available
    goal = None
    try:
        profile = request.user.profile
        goal = profile.goal_type
    except:
        pass
    
    # Filter tips based on user's goal
    tips = NutritionTip.objects.filter(is_active=True)
    if goal:
        tips = tips.filter(target_goal__in=[goal, 'general'])
    
    context = {'tips': tips}
    return render(request, 'content/tips.html', context)
