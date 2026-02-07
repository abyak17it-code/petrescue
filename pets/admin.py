from django.contrib import admin
from .models import Pet


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('name', 'pet_type', 'status', 'location', 'contact_info')
    list_filter = ('status', 'pet_type')
    search_fields = ('name', 'location', 'contact_info')
