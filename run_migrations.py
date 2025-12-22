#!/usr/bin/env python
"""Helper script to run migrations safely"""
import os
import sys
import django

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nutritrack.settings')
    django.setup()
    
    from django.core.management import call_command
    
    print("🔄 Making migrations...")
    call_command('makemigrations')
    
    print("\n🔄 Running migrations...")
    call_command('migrate')
    
    print("\n✅ Migrations completed successfully!")