from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Response, User
from .tasks import send_notification_task

# Сигнал перехватывает создание отклика и передает задачу Celery
@receiver(post_save, sender=Response)
def response_created(sender, instance, created, **kwargs):
    if created:
        send_notification_task.delay(instance.id, 'new_response')

# Сигнал для принятого отклика
@receiver(post_save, sender=Response)
def response_accepted(sender, instance, **kwargs):
    if instance.status and not kwargs.get('created', False):
        send_notification_task.delay(instance.id, 'response_accepted')
