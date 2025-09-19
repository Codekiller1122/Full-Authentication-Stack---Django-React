from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
class Command(BaseCommand):
    help = 'Create local superuser demo'
    def handle(self, *args, **options):
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin','admin@example.com','password')
            self.stdout.write(self.style.SUCCESS('Created admin/admin@example.com password'))
        else:
            self.stdout.write('Admin exists')
