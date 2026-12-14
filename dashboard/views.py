
from django.shortcuts import redirect


def home(request):
    return redirect('store_home')
