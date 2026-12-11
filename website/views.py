from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# Create your views here.
def index_view(request):
    return HttpResponse("Welcome to my website")


def about_view(request):
    return HttpResponse("About us")


def contact_view(request):
    return HttpResponse("Contact us")
