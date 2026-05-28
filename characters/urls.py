from django.urls import path

from characters.views import api_random_character


app_name = "characters"
urlpatterns = [
    path("characters/random/", api_random_character, name="character-random"),
]