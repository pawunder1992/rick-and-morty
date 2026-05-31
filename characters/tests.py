from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from unittest.mock import patch
from .models import Character


class RandomCharacterTests(APITestCase):
    def setUp(self):
        # Додайте api_id, оскільки воно є обов'язковим у моделі
        self.char = Character.objects.create(
            id=1,
            name="Mocked Rick",
            api_id=123  # Вкажіть будь-яке число або значення, яке відповідає вашій моделі
        )
        self.url = reverse('characters:character-random')

    @patch('characters.views.get_random_character')  # Вкажіть правильний шлях до вашої функції
    def test_get_random_character_mocked(self, mock_get):
        """
        Перевіряємо, що в'ю повертає дані саме того об'єкта, який ми підсунули
        """
        # Налаштовуємо мок: що функція має повернути при виклику
        mock_get.return_value = self.char

        response = self.client.get(self.url)

        # Перевірки
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], "Mocked Rick")

        # Перевіряємо, чи функцію справді було викликано
        mock_get.assert_called_once()
