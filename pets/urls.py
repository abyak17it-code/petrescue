from django.urls import path
from .views import add_pet, pet_list, pet_detail

urlpatterns = [
    path('add/', add_pet, name='add_pet'),
    path('', pet_list, name='pet_list'),
    path('<int:pet_id>/', pet_detail, name='pet_detail'),
]
