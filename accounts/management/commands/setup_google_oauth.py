from django.core.management.base import BaseCommand
from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp
from allauth.socialaccount.providers.google.provider import GoogleProvider


class Command(BaseCommand):
    help = 'Set up Google OAuth application'

    def add_arguments(self, parser):
        parser.add_argument(
            '--client-id',
            type=str,
            help='Google OAuth Client ID',
            required=True
        )
        parser.add_argument(
            '--client-secret',
            type=str,
            help='Google OAuth Client Secret',
            required=True
        )
        parser.add_argument(
            '--domain',
            type=str,
            default='localhost:8000',
            help='Domain for the OAuth redirect (default: localhost:8000)'
        )

    def handle(self, *args, **options):
        client_id = options['client_id']
        client_secret = options['client_secret']
        domain = options['domain']

        # Get or create the site
        site, created = Site.objects.get_or_create(
            domain=domain,
            defaults={'name': f'Rural Learning Platform - {domain}'}
        )
        
        if created:
            self.stdout.write(
                self.style.SUCCESS(f'Created site: {site.name}')
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(f'Using existing site: {site.name}')
            )

        # Create or update Google OAuth app
        app, created = SocialApp.objects.get_or_create(
            provider=GoogleProvider.id,
            defaults={
                'name': 'Google OAuth',
                'client_id': client_id,
                'secret': client_secret,
            }
        )
        
        if not created:
            app.client_id = client_id
            app.secret = client_secret
            app.save()
            self.stdout.write(
                self.style.SUCCESS('Updated existing Google OAuth app')
            )
        else:
            self.stdout.write(
                self.style.SUCCESS('Created new Google OAuth app')
            )

        # Add site to the app
        app.sites.add(site)
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Google OAuth setup complete!\n'
                f'Client ID: {client_id}\n'
                f'Domain: {domain}\n'
                f'Redirect URI: http://{domain}/accounts/google/login/callback/'
            )
        )



