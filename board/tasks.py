from celery import shared_task
from django.core.mail import send_mail
from .models import Response

@shared_task
def send_notification_task(response_id, notification_type):
    try:
        resp = Response.objects.get(id=response_id)
    except Response.DoesNotExist:
        return

    if notification_type == 'new_response':
        subject = 'Новый отклик!'
        message = f'На ваше объявление "{resp.ad.title}" пришел новый отклик.'
        recipient = resp.ad.author.email
    elif notification_type == 'response_accepted':
        subject = 'Ваш отклик принят!'
        message = f'Ваш отклик на "{resp.ad.title}" был принят автором!'
        recipient = resp.author.email
    else:
        return

    send_mail(
        subject, message, 'from@mmo.ru', [recipient]
    )
    print(f"Письмо '{subject}' отправлено {recipient}")
