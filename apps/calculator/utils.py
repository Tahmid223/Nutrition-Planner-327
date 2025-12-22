from datetime import date

def calculate_age_from_group(age_group):
    """Get approximate age from age group for calculations"""
    age_map = {
        '16-29': 22,
        '30-49': 40,
        '50-69': 60,
        '70+': 75,
    }
    return age_map.get(age_group, 30)

def calculate_bmr(weight_kg, height_cm, age, gender):
    """Calculate Basal Metabolic Rate using Mifflin-St Jeor Equation"""
    weight_kg = float(weight_kg)
    height_cm = float(height_cm)
    age = int(age)
    
    if gender == 'M':
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5
    else:
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161
    
    return round(bmr, 2)

def calculate_tdee(bmr, activity_level):
    """Calculate Total Daily Energy Expenditure"""
    multipliers = {
        'sedentary': 1.2,
        'lightly_active': 1.375,
        'moderately_active': 1.55,
        'very_active': 1.725,
        'extremely_active': 1.9,
    }
    
    multiplier = multipliers.get(activity_level, 1.2)
    tdee = float(bmr) * multiplier
    return round(tdee, 2)

def calculate_target_calories(tdee, goal):
    """Adjust calories based on goal"""
    tdee = float(tdee)
    
    if goal == 'lose':
        target = tdee - 500  # 0.5kg per week deficit
    elif goal == 'gain':
        target = tdee + 500  # 0.5kg per week surplus
    else:
        target = tdee  # Maintain weight
    
    return round(target, 2)
