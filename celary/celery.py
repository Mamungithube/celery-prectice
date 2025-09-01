import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'celary.settings')  # ✅ এখানেও celary

app = Celery('celary')

app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.update(
    worker_pool = 'solo',  # Windows-এ prefork/pool সমস্যা করে
    broker_connection_retry_on_startup = True,
)

app.conf.broker_url = 'redis://redis:6379/0'
app.conf.result_backend = 'redis://redis:6379/0'