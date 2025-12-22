import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nutritrack.settings')
django.setup()

from apps.content.models import NutritionTip

# Sample nutrition tips
tips_data = [
    {
        'title': 'Drink More Water',
        'content': 'Aim for 8 glasses of water daily. Staying hydrated helps with metabolism and reduces hunger.',
        'category': 'general',
        'target_goal': 'general',
        'is_active': True
    },
    {
        'title': 'Protein is Key for Weight Loss',
        'content': 'Include lean protein in every meal. It helps preserve muscle mass while losing weight and keeps you full longer.',
        'category': 'weight_loss',
        'target_goal': 'lose',
        'is_active': True
    },
    {
        'title': 'Eat Calorie-Dense Foods',
        'content': 'Focus on nuts, avocados, whole grains, and healthy fats to increase calorie intake for healthy weight gain.',
        'category': 'weight_gain',
        'target_goal': 'gain',
        'is_active': True
    },
    {
        'title': 'Consistent Meal Timing',
        'content': 'Eat at regular intervals to maintain stable blood sugar and energy levels throughout the day.',
        'category': 'maintenance',
        'target_goal': 'maintain',
        'is_active': True
    },
    {
        'title': 'Track Your Calories',
        'content': 'Keep a food diary or use apps to monitor your daily calorie intake and ensure you meet your goals.',
        'category': 'general',
        'target_goal': 'general',
        'is_active': True
    },
    {
        'title': 'Fiber Fills You Up',
        'content': 'High-fiber foods like vegetables, fruits, and whole grains help you feel satisfied with fewer calories.',
        'category': 'weight_loss',
        'target_goal': 'lose',
        'is_active': True
    },
    {
        'title': 'Strength Training Matters',
        'content': 'Combine your nutrition plan with resistance training to build muscle and boost your metabolism.',
        'category': 'weight_gain',
        'target_goal': 'gain',
        'is_active': True
    },
    {
        'title': 'Balance Your Macros',
        'content': 'Maintain a balanced ratio of proteins, carbohydrates, and fats to sustain your current weight effectively.',
        'category': 'maintenance',
        'target_goal': 'maintain',
        'is_active': True
    }
]

for tip_data in tips_data:
    NutritionTip.objects.get_or_create(
        title=tip_data['title'],
        defaults=tip_data
    )

print("✅ Sample nutrition tips created successfully!")
print(f"Total tips: {NutritionTip.objects.count()}")
