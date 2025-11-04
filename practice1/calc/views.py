from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return render(request, 'home.html', {'name': 'kazuaki'})

def add(request):
    # Only accept POST submissions. If user visits /add via GET, render the form again.
    if request.method != 'POST':
        return render(request, 'home.html', {'name': 'kazuaki'})

    # Use get() to avoid MultiValueDictKeyError and validate inputs.
    num1 = request.POST.get('num1')
    num2 = request.POST.get('num2')

    try:
        val1 = int(num1)
        val2 = int(num2)
    except (TypeError, ValueError):
        # If conversion fails or values are missing, show the form with an error message.
        context = {'name': 'kazuaki', 'error': 'Please enter two valid integers.'}
        return render(request, 'home.html', context)

    res = val1 + val2
    return render(request, 'result.html', {'result': res})