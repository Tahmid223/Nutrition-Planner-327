from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from .models import CustomUser, EmailVerificationToken, PasswordResetToken
from .forms import RegisterForm, LoginForm, PasswordResetRequestForm, PasswordResetConfirmForm
import logging

logger = logging.getLogger(__name__)

def register_view(request):
    """Handle user registration"""
    if request.user.is_authenticated:
        return redirect('dashboard:home')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            try:
                user = form.save(commit=False)
                user.is_active = True  # Allow login before verification
                user.save()
                
                # Create verification token
                token = EmailVerificationToken.objects.create(user=user)
                
                # Send verification email with error handling
                verification_url = request.build_absolute_uri(
                    reverse('accounts:verify_email', args=[token.token])
                )
                
                try:
                    send_mail(
                        subject='Verify Your NutriTrack Account',
                        message=f'Hi {user.first_name},\n\nWelcome to NutriTrack! Click the link below to verify your email:\n{verification_url}\n\nThis link expires in 24 hours.\n\nBest regards,\nNutriTrack Team',
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[user.email],
                        fail_silently=False,
                    )
                    messages.success(request, 'Account created successfully! Please check your email to verify your account.')
                except Exception as e:
                    logger.error(f"Failed to send verification email: {str(e)}")
                    messages.warning(request, 'Account created but verification email could not be sent. You can still log in.')
                
                return redirect('accounts:login')
            except Exception as e:
                logger.error(f"Error during registration: {str(e)}")
                messages.error(request, 'An error occurred during registration. Please try again.')
        else:
            # Display form errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegisterForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def verify_email_view(request, token):
    """Handle email verification"""
    try:
        token_obj = get_object_or_404(EmailVerificationToken, token=token)
        
        if token_obj.is_valid():
            user = token_obj.user
            user.is_email_verified = True
            user.save()
            token_obj.delete()  # One-time use
            messages.success(request, 'Email verified successfully! You can now log in.')
            return redirect('accounts:login')
        else:
            messages.error(request, 'Verification link has expired. Please contact support.')
            return redirect('accounts:register')
    except Exception as e:
        logger.error(f"Error during email verification: {str(e)}")
        messages.error(request, 'Invalid verification link.')
        return redirect('accounts:register')


def login_view(request):
    """Handle user login"""
    if request.user.is_authenticated:
        return redirect('dashboard:home')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                
                # Redirect to next parameter or dashboard
                next_url = request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                return redirect('dashboard:home')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    """Handle user logout"""
    user_name = request.user.first_name or request.user.username
    logout(request)
    messages.info(request, f'Goodbye {user_name}! You have been logged out successfully.')
    return redirect('home')


def password_reset_request_view(request):
    """Handle password reset request"""
    if request.method == 'POST':
        form = PasswordResetRequestForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            try:
                user = CustomUser.objects.get(email=email)
                
                # Delete old tokens for this user
                PasswordResetToken.objects.filter(user=user).delete()
                
                # Create new token
                token = PasswordResetToken.objects.create(user=user)
                
                reset_url = request.build_absolute_uri(
                    reverse('accounts:password_reset_confirm', args=[token.token])
                )
                
                try:
                    send_mail(
                        subject='Reset Your NutriTrack Password',
                        message=f'Hi {user.first_name or user.username},\n\nClick the link below to reset your password:\n{reset_url}\n\nThis link expires in 1 hour.\n\nIf you didn\'t request this, please ignore this email.\n\nBest regards,\nNutriTrack Team',
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[user.email],
                        fail_silently=False,
                    )
                    messages.success(request, 'Password reset link has been sent to your email.')
                except Exception as e:
                    logger.error(f"Failed to send password reset email: {str(e)}")
                    messages.error(request, 'Failed to send email. Please try again later.')
                    return render(request, 'accounts/password_reset_request.html', {'form': form})
                
                return redirect('accounts:login')
                
            except CustomUser.DoesNotExist:
                # Don't reveal if email exists for security
                messages.success(request, 'If that email exists, a password reset link has been sent.')
                return redirect('accounts:login')
        else:
            for error in form.errors.values():
                messages.error(request, error.as_text())
    else:
        form = PasswordResetRequestForm()
    
    return render(request, 'accounts/password_reset_request.html', {'form': form})


def password_reset_confirm_view(request, token):
    """Handle password reset confirmation"""
    try:
        token_obj = get_object_or_404(PasswordResetToken, token=token)
        
        if not token_obj.is_valid():
            messages.error(request, 'Password reset link has expired. Please request a new one.')
            return redirect('accounts:password_reset_request')
        
        if request.method == 'POST':
            form = PasswordResetConfirmForm(request.POST)
            if form.is_valid():
                try:
                    user = token_obj.user
                    password = form.cleaned_data['password1']
                    user.set_password(password)
                    user.save()
                    token_obj.delete()  # One-time use
                    messages.success(request, 'Password has been reset successfully! You can now log in.')
                    return redirect('accounts:login')
                except Exception as e:
                    logger.error(f"Error resetting password: {str(e)}")
                    messages.error(request, 'An error occurred. Please try again.')
            else:
                # Display form errors
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, error)
        else:
            form = PasswordResetConfirmForm()
        
        return render(request, 'accounts/password_reset_confirm.html', {'form': form, 'token': token})
        
    except Exception as e:
        logger.error(f"Error in password reset confirm: {str(e)}")
        messages.error(request, 'Invalid or expired reset link.')
        return redirect('accounts:password_reset_request')