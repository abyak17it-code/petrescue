from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Pet
from .forms import PetForm


@login_required
def add_pet(request):
    if request.method == 'POST':
        form = PetForm(request.POST, request.FILES)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.owner = request.user
            pet.save()
            messages.success(request, "Pet added successfully.")
            return redirect('pet_list')
    else:
        form = PetForm()

    return render(request, 'pets/add_pet.html', {'form': form})


def pet_list(request):
    pets = Pet.objects.all().order_by('-created_at')
    return render(request, 'pets/pet_list.html', {'pets': pets})


def pet_detail(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    return render(request, 'pets/pet_detail.html', {'pet': pet})

# EDIT PET
def edit_pet(request, id):
    pet = get_object_or_404(Pet, id=id)

    if request.method == 'POST':
        form = PetForm(request.POST, instance=pet)
        if form.is_valid():
            form.save()
            return redirect('pet_list')
    else:
        form = PetForm(instance=pet)

    return render(request, 'pets/edit_pet.html', {'form': form})


# DELETE PET
def delete_pet(request, id):
    pet = get_object_or_404(Pet, id=id)
    pet.delete()
    return redirect('pet_list')