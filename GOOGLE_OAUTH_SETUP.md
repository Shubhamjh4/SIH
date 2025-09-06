# Google OAuth Setup Guide

This guide will help you set up Google OAuth authentication for your Rural Learning Platform.

## Prerequisites

- Django project is set up and running
- Google Cloud Console account
- Internet connection

## Step 1: Google Cloud Console Setup

1. **Go to Google Cloud Console**
   - Visit [https://console.cloud.google.com/](https://console.cloud.google.com/)

2. **Create or Select Project**
   - Create a new project or select an existing one
   - Note down your project ID

3. **Enable Google+ API**
   - Go to "APIs & Services" > "Library"
   - Search for "Google+ API" and enable it
   - Also enable "Google OAuth2 API" if available

4. **Create OAuth 2.0 Credentials**
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth 2.0 Client ID"
   - Choose "Web application" as the application type
   - Set the name (e.g., "Rural Learning Platform")

5. **Configure Authorized Redirect URIs**
   - For development: `http://localhost:8000/accounts/google/login/callback/`
   - For production: `https://yourdomain.com/accounts/google/login/callback/`
   - Add both if you plan to test locally and deploy

6. **Get Credentials**
   - Copy the Client ID and Client Secret
   - Keep these secure and don't commit them to version control

## Step 2: Django Configuration

### Option A: Using the Setup Script (Recommended)

1. **Run the setup script:**
   ```bash
   python setup_google_oauth.py
   ```

2. **Follow the prompts:**
   - Enter your Google OAuth Client ID
   - Enter your Google OAuth Client Secret
   - Enter your domain (default: localhost:8000)

### Option B: Manual Setup

1. **Run the management command:**
   ```bash
   python manage.py setup_google_oauth --client-id YOUR_CLIENT_ID --client-secret YOUR_CLIENT_SECRET --domain localhost:8000
   ```

2. **For production, update the domain:**
   ```bash
   python manage.py setup_google_oauth --client-id YOUR_CLIENT_ID --client-secret YOUR_CLIENT_SECRET --domain yourdomain.com
   ```

## Step 3: Environment Variables (Production)

For production deployment, set these environment variables:

```bash
# In your .env file or environment
GOOGLE_OAUTH_CLIENT_ID=your_client_id_here
GOOGLE_OAUTH_CLIENT_SECRET=your_client_secret_here
```

Then update your settings to use environment variables:

```python
# In settings.py
import os

SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': ['profile', 'email'],
        'AUTH_PARAMS': {'access_type': 'online'},
        'OAUTH_PKCE_ENABLED': True,
        'APP': {
            'client_id': os.getenv('GOOGLE_OAUTH_CLIENT_ID'),
            'secret': os.getenv('GOOGLE_OAUTH_CLIENT_SECRET'),
        }
    }
}
```

## Step 4: Test the Integration

1. **Start your Django server:**
   ```bash
   python manage.py runserver
   ```

2. **Visit the login page:**
   - Go to `http://localhost:8000/login/`
   - You should see a "Continue with Google" button

3. **Test Google Login:**
   - Click the Google button
   - You'll be redirected to Google's OAuth page
   - After authentication, you'll be redirected back to your home page

4. **Test Google Signup:**
   - Go to `http://localhost:8000/register/`
   - Click the "Sign up with Google" button
   - New users will be automatically created with a UserProfile

## Features Implemented

### ✅ What's Working

- **Google OAuth Integration**: Users can sign in/up with Google
- **Automatic User Creation**: New Google users get a UserProfile automatically
- **Email Verification**: Google accounts are considered verified
- **Seamless Integration**: Works alongside existing email/password authentication
- **Database Integration**: Google users are properly stored in your database
- **UI Integration**: Beautiful Google login buttons on login/register pages

### 🔧 Technical Details

- **Custom Adapters**: Handle user creation and profile setup
- **Social Account Integration**: Uses django-allauth for OAuth
- **Database Compatibility**: Works with your existing User and UserProfile models
- **Security**: Proper OAuth 2.0 implementation with PKCE

## Troubleshooting

### Common Issues

1. **"Invalid redirect URI" error**
   - Check that your redirect URI in Google Console matches exactly
   - Ensure the domain is correct (localhost:8000 for development)

2. **"Client ID not found" error**
   - Verify the Client ID is correct
   - Check that the OAuth app is properly configured in Django admin

3. **User not created after Google login**
   - Check the CustomSocialAccountAdapter in accounts/adapters.py
   - Verify UserProfile model is working correctly

4. **Template errors**
   - Ensure all templates are in the correct location
   - Check that allauth URLs are properly included

### Debug Steps

1. **Check Django Admin:**
   - Go to `/admin/`
   - Check "Sites" and "Social Applications"
   - Verify your Google OAuth app is configured

2. **Check Logs:**
   - Look at Django console output for errors
   - Check browser developer tools for JavaScript errors

3. **Test URLs:**
   - Visit `/accounts/google/login/` directly
   - Check if the OAuth flow starts correctly

## Production Deployment

### Security Considerations

1. **Environment Variables**: Never hardcode credentials
2. **HTTPS**: Always use HTTPS in production
3. **Domain Validation**: Ensure redirect URIs match your production domain
4. **Secret Management**: Use secure secret management for production

### Deployment Checklist

- [ ] Set up Google OAuth app with production domain
- [ ] Configure environment variables
- [ ] Test OAuth flow in production
- [ ] Set up proper logging
- [ ] Configure backup authentication methods

## Support

If you encounter issues:

1. Check the Django logs for error messages
2. Verify your Google Cloud Console configuration
3. Ensure all dependencies are installed (`pip install -r requirements.txt`)
4. Check that migrations are applied (`python manage.py migrate`)

## Files Modified

- `learning_platform/settings.py` - Added allauth configuration
- `learning_platform/urls.py` - Added allauth URLs
- `accounts/adapters.py` - Custom adapters for user creation
- `accounts/views.py` - Added Google login view
- `accounts/urls.py` - Added Google login URL
- `templates/registration/login.html` - Added Google login button
- `templates/registration/register.html` - Added Google signup button
- `requirements.txt` - Added dependencies
- `accounts/management/commands/setup_google_oauth.py` - Setup command
- `setup_google_oauth.py` - Interactive setup script

The Google OAuth integration is now complete and ready to use! 🎉



