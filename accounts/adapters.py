from allauth.account.adapter import DefaultAccountAdapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.contrib.auth.models import User
from .models import UserProfile

class CustomAccountAdapter(DefaultAccountAdapter):
    def save_user(self, request, user, form, commit=True):
        user = super().save_user(request, user, form, commit)
        if commit:
            # Ensure UserProfile is created for new users
            if not hasattr(user, 'userprofile'):
                UserProfile.objects.create(user=user)
        return user

class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        """
        Invoked just after a user successfully authenticates via a
        social provider, but before the login is actually processed.
        """
        # This is called after the user is authenticated but before login
        pass

    def populate_user(self, request, sociallogin, data):
        """
        Populates user information from social provider data.
        """
        user = super().populate_user(request, sociallogin, data)
        
        # Extract additional data from Google
        if sociallogin.account.provider == 'google':
            extra_data = sociallogin.account.extra_data
            
            # Set first_name and last_name from Google data
            if 'given_name' in extra_data:
                user.first_name = extra_data.get('given_name', '')
            if 'family_name' in extra_data:
                user.last_name = extra_data.get('family_name', '')
            
            # Set email as username if not already set
            if not user.username and user.email:
                user.username = user.email.split('@')[0]
                # Ensure username is unique
                counter = 1
                original_username = user.username
                while User.objects.filter(username=user.username).exists():
                    user.username = f"{original_username}{counter}"
                    counter += 1
        
        return user

    def save_user(self, request, sociallogin, form=None):
        """
        Saves a newly signed up social login user.
        """
        user = super().save_user(request, sociallogin, form)
        
        # Create UserProfile for social login users
        if not hasattr(user, 'userprofile'):
            UserProfile.objects.create(
                user=user,
                email_verified=True,  # Google accounts are already verified
                role='student'  # Default role for social login users
            )
        
        return user



