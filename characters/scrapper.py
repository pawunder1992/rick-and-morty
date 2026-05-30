import django
import requests
from django.conf import settings
from django.db import IntegrityError

from characters.models import Character


def scrapper_characters():
    url_to_scrape = settings.RICK_AND_MORTY_CHARACTER



    characters = []
    while url_to_scrape:
        response = requests.get(url_to_scrape).json()
        for character_dict in response["results"]:
            characters.append(
                Character(
                    api_id=character_dict["id"],
                    name=character_dict["name"],
                    status=character_dict["status"],
                    species=character_dict["species"],
                    gender=character_dict["gender"],
                    image=character_dict["image"],
                ))
        url_to_scrape = response["info"]["next"]

    return characters

def save_characters(characters):
    for character in characters:
        try:
            character.save()
        except IntegrityError:
            print(f"Character {character.id} already exists")

def sync_character_with_api():
    characters = scrapper_characters()
    save_characters(characters)

