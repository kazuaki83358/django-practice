from django.shortcuts import render
from .models import Destination

def index(request):
    dest1 = Destination(
        name='Maldives',
        description='Beautiful island with beaches and luxury resorts.',
        price=550.00,
        image_url='destination_3.jpg',
        offer=True
    )

    dest2 = Destination(
        name='Switzerland',
        description='Scenic landscapes with mountains and lakes.',
        price=750.00,
        image_url='destination_2.jpg',
        offer=False
    )

    dest3 = Destination(
        name='Italy',
        description='Rich history, art, and delicious cuisine.',
        price=650.00,
        image_url='destination_1.jpg',
        offer=False
    )

    dests = [dest1, dest2, dest3]

    return render(request, 'index.html', {'dests': dests})
