from django.shortcuts import render
from django.http import HttpResponse
from .models import Tane
from django.template import loader

def wildlife_list(request):
    specimens = Tane.objects.all().values()
    template = loader.get_template('wildlife_list.html')
    context = {
        'specimens': specimens,
    }
    return HttpResponse(template.render(context, request))

def details(request, id):
    specimen = Tane.objects.get(id=id)
    template = loader.get_template('details.html')
    context = {
        'specimen': specimen,
    }
    return HttpResponse(template.render(context, request))
