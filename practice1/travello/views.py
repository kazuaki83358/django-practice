from django.shortcuts import render
from .models import Destination

def index(request):
    dest1 = Destination(
        name='Maldives',
        description='Beautiful island with beaches and luxury resorts.',
        price=50000.00
    )

    return render(request, 'index.html', {'dest1': dest1})
