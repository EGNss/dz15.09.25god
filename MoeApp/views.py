from django.shortcuts import render
from django.http import HttpResponse
from .forms import Faculter

def index(request):
    return render(request, 'index.html')

def userForm(request):
    # name = request.POST.get('InpName', "Неизвестный")
    # date = request.POST.get("UserDate")
    # email = request.POST.get("InpEmail")
    # student = request.POST.getlist("stud")
    myocenki = request.POST.getlist("ocenki")
    myname = request.POST.get("name")
    mysurname = request.POST.get("surname")
    myposeshyaemost = request.POST.get("poseshyaemost")
    return HttpResponse(f"{myname}, {myocenki}, {mysurname}, {myposeshyaemost}")

def djangoForms(request):
    if request.method == "POST":
        name = request.POST.get("name")
        hours = request.POST.get("hours")
        return HttpResponse(f"{name}, {hours}")
    else:
        usform = Faculter()
        return render(request, "df.html")