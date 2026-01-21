from django.shortcuts import render
from django.template.response import TemplateResponse
from django.http import *
from .forms import UserForm
from .models import Person


# получение данных из БД и загрузка index.html 
def index(request): 
    userform = UserForm()
    people = Person.objects.all()
    return render(request, 'firstapp/index.html', {'people': people, 'form': userform})

# сохранение данных в БД 
def create(request):
    if request.method == 'POST':
        klient = Person()
        klient.name = request.POST.get('name')
        klient.age = request.POST.get('age')
        klient.save()
    return HttpResponseRedirect('/')

# изменение данных в БД
def edit(request, id):
    userform = UserForm()
    try:
        person = Person.objects.get(id=id)

        if request.method == 'POST':
            person.name = request.POST.get('name')
            person.age = request.POST.get('age')
            person.save()
            return HttpResponseRedirect('/')
        else:
            return render(request, "firstapp/edit.html", {'person': person, 'form': userform})
    except Person.DoesNotExist:
        return HttpResponseNotFound("<h2>Клиент не найден</h2>")
    
# удаление данных из БД
def delete(request, id):
    try:
        person = Person.objects.get(id=id)
        person.delete()
        return HttpResponseRedirect('/')
    except Person.DoesNotExist:
        return HttpResponseNotFound("<h2>Клиент не найден</h2>")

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

