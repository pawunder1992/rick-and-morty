from characters.scrapper import sync_character_with_api
from characters.models import Character

from celery import shared_task


@shared_task
def run_sync_with_api():
    sync_character_with_api()
