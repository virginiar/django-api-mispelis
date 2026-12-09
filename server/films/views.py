from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.pagination import PageNumberPagination
from .models import Film, FilmGenre
from .serializers import FilmSerializer, FilmGenreSerializer

# Create your views here.
class FilmViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer

    # Sistema de filtros
    filter_backends = [DjangoFilterBackend,
                       filters.SearchFilter, 
                       filters.OrderingFilter]
    search_fields = ['title', 'year', 'genres__name']
    ordering_fields = ['title', 'year', 'genres__name']
    filterset_fields = {
        'year': ['lte', 'gte'],  # Año menor o igual, mayor o igual que
        'genres': ['exact']      # Género exacto
    }

    # Sistema de paginación
    pagination_class = PageNumberPagination
    pagination_class.page_size = 8  # películas por página


class GenreViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FilmGenre.objects.all()
    serializer_class = FilmGenreSerializer
    # Identificando los géneros por el slug
    lookup_field = 'slug'
