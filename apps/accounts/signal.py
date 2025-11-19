from django.db.models.signals import post_migrate
from django.dispatch import receiver

from apps.accounts.models import Member


@receiver(post_migrate)
def create_superuser(sender, **kwargs):
    if sender.name != 'apps.accounts': return
    email = 'jesus.vacca99@gmail.com'
    password = '1234567890'
    if not Member.objects.filter(email=email).exists():
        Member.objects.create_superuser(
            email=email,
            password=password,
            **{
                'first_name': 'Jesús Rodolfo',
                'last_name':'Vacca Romero',
                'phone_number':'3117984623'
            }
        )


