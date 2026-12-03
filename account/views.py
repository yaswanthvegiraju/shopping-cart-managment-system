from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import registerForm,loginForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

# Create your views here.

def Login(request):
    if request.method == 'GET':
        empty=loginForm()
        return render(request,'account/login.html',{'empty':empty})
    if request.method == 'POST':
        dataform = loginForm(request.POST) 
        if dataform.is_valid() == True:
            n=dataform.cleaned_data['name']
            pwd = dataform.cleaned_data['password']
            uobj=authenticate(username =n,password = pwd)
            if uobj is None:
                return redirect('loginurl')
            else:
                login(request,uobj)
                return redirect('homeurl')
        else:
            return render(request,'account/login.html')

def register(request):
    if request.method == 'GET':
        emptyForm=registerForm()
        return render(request,'account/register.html',{'empty':emptyForm})
     

    if request.method == 'POST':
        dataform= registerForm(request.POST)
        if dataform.is_valid() == True:
            n = dataform.cleaned_data['name']
            pwd=dataform.cleaned_data['password']
            email=dataform.cleaned_data['email']
            uobj = User.objects.create(username=n,password=pwd,email=email)
            uobj.set_password(pwd)
            uobj.save()
            return redirect('loginurl')
        else:
            return render(request,'account/register.html')

def Logout(request):
    logout(request)
    return redirect('loginurl')
