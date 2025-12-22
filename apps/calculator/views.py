from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import UserProfile, CalorieCalculation
from .utils import calculate_bmr, calculate_tdee, calculate_target_calories, calculate_age_from_group

@login_required
def wizard_start(request):
    # Initialize or reset wizard session
    request.session['wizard_data'] = {}
    return redirect('calculator:step', step=1)

@login_required
def wizard_step(request, step):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    # Get wizard data from session
    wizard_data = request.session.get('wizard_data', {})
    
    if step == 1:
        # Age Group Selection
        if request.method == 'POST':
            age_group = request.POST.get('age_group')
            if age_group:
                wizard_data['age_group'] = age_group
                request.session['wizard_data'] = wizard_data
                request.session.modified = True  # Mark session as modified
                profile.age_group = age_group
                profile.save()
                return redirect('calculator:step', step=2)
            else:
                messages.error(request, 'Please select an age group.')
        return render(request, 'calculator/wizard_age.html', {'profile': profile})
    
    elif step == 2:
        # Validate previous step
        if not wizard_data.get('age_group') and not profile.age_group:
            messages.warning(request, 'Please complete the previous steps first.')
            return redirect('calculator:step', step=1)
        
        # Gender Selection
        if request.method == 'POST':
            gender = request.POST.get('gender')
            if gender in ['M', 'F']:
                wizard_data['gender'] = gender
                request.session['wizard_data'] = wizard_data
                request.session.modified = True
                profile.gender = gender
                profile.save()
                return redirect('calculator:step', step=3)
            else:
                messages.error(request, 'Please select a gender.')
        return render(request, 'calculator/wizard_gender.html', {'profile': profile})
    
    elif step == 3:
        # Validate previous steps
        if not wizard_data.get('gender') and not profile.gender:
            messages.warning(request, 'Please complete the previous steps first.')
            return redirect('calculator:step', step=2)
        
        # Measurements
        if request.method == 'POST':
            height = request.POST.get('height')
            current_weight = request.POST.get('current_weight')
            target_weight = request.POST.get('target_weight')
            
            # Validation
            try:
                height = float(height)
                current_weight = float(current_weight)
                target_weight = float(target_weight)
                
                if height <= 0 or height > 300:
                    messages.error(request, 'Please enter a valid height (1-300 cm).')
                    return render(request, 'calculator/wizard_measurements.html', {'profile': profile})
                
                if current_weight <= 0 or current_weight > 500:
                    messages.error(request, 'Please enter a valid current weight (1-500 kg).')
                    return render(request, 'calculator/wizard_measurements.html', {'profile': profile})
                
                if target_weight <= 0 or target_weight > 500:
                    messages.error(request, 'Please enter a valid target weight (1-500 kg).')
                    return render(request, 'calculator/wizard_measurements.html', {'profile': profile})
                
                wizard_data['height'] = height
                wizard_data['current_weight'] = current_weight
                wizard_data['target_weight'] = target_weight
                request.session['wizard_data'] = wizard_data
                request.session.modified = True
                
                profile.height_cm = height
                profile.current_weight_kg = current_weight
                profile.target_weight_kg = target_weight
                profile.save()
                return redirect('calculator:step', step=4)
            except (ValueError, TypeError):
                messages.error(request, 'Please enter valid numbers.')
        
        return render(request, 'calculator/wizard_measurements.html', {'profile': profile})
    
    elif step == 4:
        # Validate previous steps
        if not wizard_data.get('height') and not profile.height_cm:
            messages.warning(request, 'Please complete the previous steps first.')
            return redirect('calculator:step', step=3)
        
        # Activity Level
        if request.method == 'POST':
            activity_level = request.POST.get('activity_level')
            valid_levels = ['sedentary', 'lightly_active', 'moderately_active', 'very_active', 'extremely_active']
            if activity_level in valid_levels:
                wizard_data['activity_level'] = activity_level
                request.session['wizard_data'] = wizard_data
                request.session.modified = True
                profile.activity_level = activity_level
                profile.save()
                return redirect('calculator:step', step=5)
            else:
                messages.error(request, 'Please select a valid activity level.')
        return render(request, 'calculator/wizard_activity.html', {'profile': profile})
    
    elif step == 5:
        # Validate previous steps
        if not wizard_data.get('activity_level') and not profile.activity_level:
            messages.warning(request, 'Please complete the previous steps first.')
            return redirect('calculator:step', step=4)
        
        # Goal Selection
        if request.method == 'POST':
            goal = request.POST.get('goal')
            if goal in ['lose', 'maintain', 'gain']:
                wizard_data['goal'] = goal
                request.session['wizard_data'] = wizard_data
                request.session.modified = True
                profile.goal_type = goal
                profile.save()
                
                # Calculate results
                try:
                    age = calculate_age_from_group(profile.age_group)
                    bmr = calculate_bmr(
                        profile.current_weight_kg,
                        profile.height_cm,
                        age,
                        profile.gender
                    )
                    tdee = calculate_tdee(bmr, profile.activity_level)
                    target_calories = calculate_target_calories(tdee, profile.goal_type)
                    
                    # Save calculation
                    CalorieCalculation.objects.create(
                        user=request.user,
                        bmr=bmr,
                        tdee=tdee,
                        target_calories=target_calories
                    )
                    
                    # Clear wizard session data
                    request.session.pop('wizard_data', None)
                    request.session.modified = True
                    
                    messages.success(request, 'Your calorie target has been calculated!')
                    return redirect('calculator:results')
                except Exception as e:
                    messages.error(request, f'Error calculating results: {str(e)}')
                    return render(request, 'calculator/wizard_goals.html', {'profile': profile})
            else:
                messages.error(request, 'Please select a valid goal.')
        return render(request, 'calculator/wizard_goals.html', {'profile': profile})
    
    # Invalid step
    return redirect('calculator:step', step=1)

@login_required
def results_view(request):
    try:
        profile = request.user.profile
        calculation = request.user.calculations.first()
        
        if not calculation:
            messages.warning(request, 'Please complete the calculator first.')
            return redirect('calculator:step', step=1)
        
        context = {
            'profile': profile,
            'calculation': calculation,
        }
        return render(request, 'calculator/results.html', context)
    except UserProfile.DoesNotExist:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('calculator:step', step=1)