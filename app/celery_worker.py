from celery import Celery
import os
from dotenv import load_dotenv

load_dotenv()

celery = Celery('tasks', broker=os.getenv("RABBITMQ_BROKER_URL"))
celery.conf.update(task_serializer='json')
