from django.shortcuts import render
from django.template.response import TemplateResponse
from django.http import HttpResponse, HttpResponsePermanentRedirect, HttpResponseRedirect


def index(request):
    # header = 'Персональные данные'
    # langs = ["Английский", "Немецкий", "Испанский"] # массив
    # user = {"name": "Максим,", "age": 30} # словарь
    # addr = ("Виноградная", 23, 45) # кортеж
    # data = {'header': header, 'langs': langs, 'user': user, 'address': addr}
    return render(request, 'firstapp/home.html')

def about(request):
    return HttpResponse("About")

def contact(request):
    return HttpResponseRedirect("/about")

def details(request):
    return HttpResponsePermanentRedirect('/')

def products(request, productid = 1):
    category = request.GET.get('cat', '')
    output = '<h2>Продукт № {0} Категория: {1}</h2>'.format(productid, category)
    return HttpResponse(output)

def users(request):
    id = request.GET.get('id', 1)
    name = request.GET.get('name', 'Максим')
    output = '<h2>Пользователь</h2><h3>id: {0} Имя: {1}</h3>'.format(id, name)
    return HttpResponse(output)

