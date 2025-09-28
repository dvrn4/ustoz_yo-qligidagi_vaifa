from django.shortcuts import render
from rest_framework.generics import ListAPIView
from .models import Film
from .serializers import FilmSerializer

class FilmListView(ListAPIView):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer


# Create your views here.