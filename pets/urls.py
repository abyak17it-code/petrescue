from django.urls import path
from .views import (
    add_pet,
    pet_list,
    pet_detail,
    edit_pet,
    delete_pet
)

urlpatterns = [
    path('add/', add_pet, name='add_pet'),
    path('', pet_list, name='pet_list'),
    path('<int:id>/', pet_detail, name='pet_detail'),
    path('pet/edit/<int:id>/', edit_pet, name='edit_pet'),
    path('pet/delete/<int:id>/', delete_pet, name='delete_pet'),
]
