import subprocess
from django.core.management.base import BaseCommand
from core.models import Company
from django.db import connection
from django.conf import settings


class Command(BaseCommand):
    help = "Create database for a new tenant and apply migrations"

    def add_arguments(self, parser):
        parser.add_argument('company_name')
        parser.add_argument('contact_email')
        parser.add_argument('database_name')

    def handle(self, *args, **kwargs):
        name = kwargs['company_name']
        email = kwargs['contact_email']
        db_name = kwargs['database_name']

        # Create Company instance
        company = Company.objects.create(
            name=name,
            contact_email=email,
            database_name=db_name,
        )

        self.stdout.write(self.style.SUCCESS(f"✅ Company {name} created."))

        # Create the PostgreSQL database
        with connection.cursor() as cursor:
            try:
                cursor.execute(f"CREATE DATABASE {db_name};")
                self.stdout.write(self.style.SUCCESS(f"✅ Database '{db_name}' created."))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"❌ Failed to create DB: {e}"))
                return

        # Run migrations for that DB
        db_config = {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': company.database_name,
            'USER': company.db_user,
            'PASSWORD': company.db_password,
            'HOST': company.db_host,
            'PORT': company.db_port,
        }

        settings.DATABASES[db_name] = db_config

        subprocess.run(['python', 'manage.py', 'migrate', '--database', db_name])
