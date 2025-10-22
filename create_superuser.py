import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pretix.settings')
django.setup()

from pretix.base.models import User

try:
    user = User.objects.create_superuser('admin', 'franckliny77@gmail.com', 'password')
    print("Superuser created successfully!")
except Exception as e:
    print(f"Error creating superuser: {e}")
