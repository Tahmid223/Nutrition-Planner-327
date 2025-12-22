from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from .models import WeightEntry
from datetime import date, datetime
import csv
import json

@login_required
def log_weight_view(request):
    if request.method == 'POST':
        try:
            weight_kg = float(request.POST.get('weight_kg', 0))
            log_date_str = request.POST.get('log_date', '')
            notes = request.POST.get('notes', '').strip()
            
            # Validate weight
            if weight_kg <= 0 or weight_kg > 500:
                messages.error(request, 'Please enter a valid weight (1-500 kg).')
                return render(request, 'progress/log_weight.html')
            
            # Parse date
            if log_date_str:
                try:
                    log_date = datetime.strptime(log_date_str, '%Y-%m-%d').date()
                except ValueError:
                    messages.error(request, 'Invalid date format.')
                    return render(request, 'progress/log_weight.html')
            else:
                log_date = date.today()
            
            # Check for future dates
            if log_date > date.today():
                messages.error(request, 'Cannot log weight for future dates.')
                return render(request, 'progress/log_weight.html')
            
            # Check for duplicate entries on the same date
            existing_entry = WeightEntry.objects.filter(
                user=request.user, 
                log_date=log_date
            ).first()
            
            if existing_entry:
                messages.warning(request, f'You already logged weight for {log_date}. Entry updated.')
                existing_entry.weight_kg = weight_kg
                existing_entry.notes = notes
                existing_entry.save()
            else:
                WeightEntry.objects.create(
                    user=request.user,
                    weight_kg=weight_kg,
                    log_date=log_date,
                    notes=notes
                )
                messages.success(request, 'Weight logged successfully!')
            
            return redirect('progress:view')
            
        except (ValueError, TypeError):
            messages.error(request, 'Please enter valid values.')
            return render(request, 'progress/log_weight.html')
    
    return render(request, 'progress/log_weight.html')

@login_required
def progress_view(request):
    entries = WeightEntry.objects.filter(user=request.user).order_by('log_date')
    
    if not entries.exists():
        return render(request, 'progress/view_progress.html', {
            'entries': [],
            'chart_data': json.dumps({'dates': [], 'weights': [], 'target': None}),
        })
    
    # Prepare data for Chart.js
    chart_data = {
        'dates': [entry.log_date.strftime('%Y-%m-%d') for entry in entries],
        'weights': [float(entry.weight_kg) for entry in entries],
    }
    
    # Get target weight if available
    try:
        profile = request.user.profile
        chart_data['target'] = float(profile.target_weight_kg) if profile.target_weight_kg else None
    except:
        chart_data['target'] = None
    
    context = {
        'entries': entries.order_by('-log_date'),  # Show recent first in table
        'chart_data': json.dumps(chart_data),
    }
    return render(request, 'progress/view_progress.html', context)

@login_required
def history_view(request):
    entries = WeightEntry.objects.filter(user=request.user).order_by('-log_date')
    context = {'entries': entries}
    return render(request, 'progress/history.html', context)

@login_required
def export_data_view(request):
    # Create the HttpResponse object with CSV header
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="nutritrack_weight_data.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Date', 'Weight (kg)', 'Notes'])
    
    entries = WeightEntry.objects.filter(user=request.user).order_by('log_date')
    for entry in entries:
        writer.writerow([
            entry.log_date.strftime('%Y-%m-%d'),
            float(entry.weight_kg),
            entry.notes or ''
        ])
    
    return response