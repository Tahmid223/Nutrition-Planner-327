from django.contrib import admin
from .models import NutritionTip

@admin.register(NutritionTip)
class NutritionTipAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'target_goal', 'is_active', 'created_at']
    list_filter = ['category', 'target_goal', 'is_active']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'
