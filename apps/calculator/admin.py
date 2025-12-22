from django.contrib import admin
from .models import UserProfile, CalorieCalculation

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'age_group', 'gender', 'goal_type', 'activity_level']
    list_filter = ['age_group', 'gender', 'goal_type', 'activity_level']
    search_fields = ['user__username', 'user__email']

@admin.register(CalorieCalculation)
class CalorieCalculationAdmin(admin.ModelAdmin):
    list_display = ['user', 'bmr', 'tdee', 'target_calories', 'calculated_at']
    list_filter = ['calculated_at']
    search_fields = ['user__username']
    date_hierarchy = 'calculated_at'
