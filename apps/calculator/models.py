from django.db import models
from apps.accounts.models import CustomUser

class UserProfile(models.Model):
    AGE_GROUPS = [
        ('16-29', '16-29 years'),
        ('30-49', '30-49 years'),
        ('50-69', '50-69 years'),
        ('70+', '70+ years'),
    ]
    
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    
    ACTIVITY_LEVELS = [
        ('sedentary', 'Sedentary (little or no exercise)'),
        ('lightly_active', 'Lightly Active (1-3 days/week)'),
        ('moderately_active', 'Moderately Active (3-5 days/week)'),
        ('very_active', 'Very Active (6-7 days/week)'),
        ('extremely_active', 'Extremely Active (physical job or training twice per day)'),
    ]
    
    GOAL_CHOICES = [
        ('lose', 'Lose Weight'),
        ('maintain', 'Maintain Weight'),
        ('gain', 'Gain Weight'),
    ]
    
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    age_group = models.CharField(max_length=10, choices=AGE_GROUPS, null=True, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    height_cm = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    current_weight_kg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    target_weight_kg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    activity_level = models.CharField(max_length=20, choices=ACTIVITY_LEVELS, null=True, blank=True)
    goal_type = models.CharField(max_length=10, choices=GOAL_CHOICES, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile for {self.user.username}"

class CalorieCalculation(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='calculations')
    bmr = models.DecimalField(max_digits=7, decimal_places=2)
    tdee = models.DecimalField(max_digits=7, decimal_places=2)
    target_calories = models.DecimalField(max_digits=7, decimal_places=2)
    formula_used = models.CharField(max_length=50, default='Mifflin-St Jeor')
    calculated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-calculated_at']

    def __str__(self):
        return f"Calculation for {self.user.username} on {self.calculated_at.date()}"
