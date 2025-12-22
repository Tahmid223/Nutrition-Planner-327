from django.contrib import admin
from .models import WeightEntry

@admin.register(WeightEntry)
class WeightEntryAdmin(admin.ModelAdmin):
    list_display = ['user', 'weight_kg', 'log_date', 'created_at']
    list_filter = ['log_date', 'created_at']
    search_fields = ['user__username']
    date_hierarchy = 'log_date'
