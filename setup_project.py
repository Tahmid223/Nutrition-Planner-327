#!/usr/bin/env python
"""
NutriTrack Project Setup Script
Run this after installing requirements to set up the database
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nutritrack.settings')
django.setup()

from django.core.management import call_command
from django.contrib.auth import get_user_model
from apps.content.models import NutritionTip

User = get_user_model()

def main():
    print("=" * 60)
    print("NutriTrack Project Setup")
    print("=" * 60)
    
    # Step 1: Run migrations
    print("\n[1/4] Running database migrations...")
    try:
        call_command('migrate', '--run-syncdb')
        print("✓ Migrations completed successfully")
    except Exception as e:
        print(f"✗ Migration error: {e}")
        return
    
    # Step 2: Create superuser
    print("\n[2/4] Creating superuser account...")
    if not User.objects.filter(username='admin').exists():
        try:
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@nutritrack.com',
                password='admin123',
                first_name='Admin',
                last_name='User',
                is_email_verified=True
            )
            print("✓ Superuser created successfully")
            print("  Username: admin")
            print("  Password: admin123")
            print("  Email: admin@nutritrack.com")
        except Exception as e:
            print(f"✗ Error creating superuser: {e}")
    else:
        print("✓ Superuser already exists")
    
    # Step 3: Create sample nutrition tips
    print("\n[3/4] Creating sample nutrition tips...")
    tips_data = [
        {
            'title': 'Drink More Water',
            'content': 'Aim for 8 glasses of water daily. Staying hydrated helps with metabolism and reduces hunger.',
            'category': 'general',
            'target_goal': 'general',
        },
        {
            'title': 'Protein is Key for Weight Loss',
            'content': 'Include lean protein in every meal. It helps preserve muscle mass while losing weight and keeps you full longer.',
            'category': 'weight_loss',
            'target_goal': 'lose',
        },
        {
            'title': 'Eat Calorie-Dense Foods',
            'content': 'Focus on nuts, avocados, whole grains, and healthy fats to increase calorie intake for healthy weight gain.',
            'category': 'weight_gain',
            'target_goal': 'gain',
        },
        {
            'title': 'Consistent Meal Timing',
            'content': 'Eat at regular intervals to maintain stable blood sugar and energy levels throughout the day.',
            'category': 'maintenance',
            'target_goal': 'maintain',
        },
        {
            'title': 'Track Your Calories',
            'content': 'Keep a food diary or use apps to monitor your daily calorie intake and ensure you meet your goals.',
            'category': 'general',
            'target_goal': 'general',
        },
        {
            'title': 'Fiber Fills You Up',
            'content': 'High-fiber foods like vegetables, fruits, and whole grains help you feel satisfied with fewer calories.',
            'category': 'weight_loss',
            'target_goal': 'lose',
        },
        {
            'title': 'Strength Training Matters',
            'content': 'Combine your nutrition plan with resistance training to build muscle and boost your metabolism.',
            'category': 'weight_gain',
            'target_goal': 'gain',
        },
        {
            'title': 'Balance Your Macros',
            'content': 'Maintain a balanced ratio of proteins, carbohydrates, and fats to sustain your current weight effectively.',
            'category': 'maintenance',
            'target_goal': 'maintain',
        }
    ]
    
    created_count = 0
    for tip_data in tips_data:
        tip, created = NutritionTip.objects.get_or_create(
            title=tip_data['title'],
            defaults=tip_data
        )
        if created:
            created_count += 1
    
    print(f"✓ Created {created_count} nutrition tips")
    print(f"  Total tips in database: {NutritionTip.objects.count()}")
    
    # Step 4: Collect static files
    print("\n[4/4] Collecting static files...")
    try:
        call_command('collectstatic', '--noinput', '--clear')
        print("✓ Static files collected successfully")
    except Exception as e:
        print(f"⚠ Static files warning: {e}")
    
    # Final message
    print("\n" + "=" * 60)
    print("Setup completed successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Run the development server:")
    print("   python manage.py runserver")
    print("\n2. Access the application:")
    print("   - Main site: http://127.0.0.1:8000/")
    print("   - Admin panel: http://127.0.0.1:8000/admin/")
    print("   - Login: admin / admin123")
    print("\n3. Create a test user:")
    print("   - Go to: http://127.0.0.1:8000/accounts/register/")
    print("=" * 60)

if __name__ == '__main__':
    main()