#!/usr/bin/env python
"""
Setup script for Google OAuth configuration
Run this script to set up Google OAuth for your Django application
"""

import os
import sys
import django
from pathlib import Path

# Add the project directory to Python path
project_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(project_dir))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learning_platform.settings')
django.setup()

from django.core.management import execute_from_command_line

def main():
    print("Google OAuth Setup for Rural Learning Platform")
    print("=" * 50)
    print()
    print("To set up Google OAuth, you need:")
    print("1. Go to Google Cloud Console (https://console.cloud.google.com/)")
    print("2. Create a new project or select existing one")
    print("3. Enable Google+ API")
    print("4. Go to Credentials and create OAuth 2.0 Client ID")
    print("5. Set authorized redirect URI to: http://localhost:8000/accounts/google/login/callback/")
    print("6. Copy the Client ID and Client Secret")
    print()
    
    client_id = input("Enter your Google OAuth Client ID: ").strip()
    client_secret = input("Enter your Google OAuth Client Secret: ").strip()
    domain = input("Enter your domain (default: localhost:8000): ").strip() or "localhost:8000"
    
    if not client_id or not client_secret:
        print("Error: Both Client ID and Client Secret are required!")
        return
    
    print(f"\nSetting up Google OAuth with domain: {domain}")
    
    # Run the management command
    execute_from_command_line([
        'manage.py', 'setup_google_oauth',
        '--client-id', client_id,
        '--client-secret', client_secret,
        '--domain', domain
    ])
    
    print("\nSetup complete! You can now use Google OAuth for login/signup.")
    print("Make sure to update your Google OAuth settings in production with the correct domain.")

if __name__ == '__main__':
    main()



