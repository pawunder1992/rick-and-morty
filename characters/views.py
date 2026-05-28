from random import choice

from django.shortcuts import render
from rest_framework import status, viewsets, generics

from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from characters.models import Character
from characters.serializers import CharacterSerializer


@api_view(['GET'])
def api_random_character(request: Request):
    pks = Character.objects.values_list('id', flat=True)
    random_pk = choice(pks)
    random_obj = Character.objects.get(id=random_pk)
    serializer = CharacterSerializer(random_obj)
    return Response(serializer.data, status=status.HTTP_200_OK)


class CharacterListView(generics.ListCreateAPIView):
    serializer_class = CharacterSerializer

    def get_queryset(self):
        queryset = Character.objects.all()
        name = self.request.query_params.get('name')
        if name is not None:
            queryset = queryset.filter(name__icontains=name)
        return queryset

